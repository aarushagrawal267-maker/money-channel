"""L025_credit_cards_business: items this film adds to the kit (films/_kit/kit.py is not edited by film stages).

The world: THE PAYMENT CIRCUIT. One giant printed circuit board seen from straight above, lying on a dark bench mat:
green solder mask, copper traces under it, tinned vias, small parts with white silkscreen labels. The money's path is
the BUS, a bundle of five traces that runs as a meander DOWN column 1, UP column 2, ... (one column per chapter, six
columns). On the bus sit the STATIONS: calm ZONES (a plain dark copper pour under the mask, a white silkscreen outline
with corner marks, its label 1A ... 6F, two fiducials, a gold connector where the bus enters and leaves). Where the bus
turns from one column to the next it passes a big IC chip U1..U6 (the chapter's payoff is laser-etched into its top at
the chapter's end) and a silkscreened SECTION header J2..J6 (the next chapter's numeral, title and dates; its status
LED lights as the signal arrives). The bus LIGHTS UP behind the camera: a SIGNAL-BLUE pulse travels the board with the
story (the board samples the camera path; nothing to key by hand). White silkscreen type; gold pads; ONE accent:
SIGNAL BLUE (a lit status LED): the money's path, the key figure of a line, marks, rings, arrows.
Second motif, the film's unit: ONE GOLD PAD = $1 BILLION (gold SMD pads; a HOLLOW pad = money that went elsewhere).

Written for L025 (stage 1):
    pcb_tex()   the board's texture (4096 px image for 8192 world px, wraps): mask, traces in groups, vias, small parts
                with silkscreen labels, test points (deterministic; built once per process)
    Circuit     the board: bench mat, the PCB (texture, edge, mounting holes, gold edge fingers, legend), the bus (and
                its lit part: lit_s(t) from the camera path), the zones, the U chips' bodies, the J section headers.
                base(c, res, rect, t) redraws the plain board inside a world rect (caption mask, veils)
    BoardBand   the caption mask: the plain board over the bottom of the frame
    Veil        lets an old cluster sink back into its zone (the plain board drawn over a world rect at `strength`)
    Etch        a laser strike on a chip / a section: white-blue flash + ring (sound "stamp", a small shake)
    ChipMark    the chapter's payoff laser-etched into its U chip (kicker, line, accent line), etched at t_in
    SectionLit  a J section header's status LED and numeral light up (the next chapter starts)
    draw_pad / PadGrid   the unit: gold pads, ONE PAD = $1 BILLION. fills=[(t, lo, hi, style, dur)] restyles pad
                ranges in order ('gold', 'ghost' dashed slot, 'hollow' = gone elsewhere, 'lit' blue, 'dim'); hi may be
                fractional (31.3: the 32nd pad is 0.3 gold). cell_xy(i), width(), height()
    PartChip    an IC on a zone for one party (YOU, YOUR BANK, ...): dark until lit_t, then its name lights and its
                pin-1 LED glows blue. pin(side, f) = a point on a side for Wire
    Wire        a trace drawn on along points (copper, or blue when `lit`), with pulses=[(t0, dur)] (a glowing bead)
    LED         an SMD status LED that lights blue at t (+ an optional label)
    PayCard     a generic payment card (no brand, no number): chip, contactless mark, dots
    Slip        a paper statement slip (an illustration): header, grey rows, labelled lines that appear on cue
    MoneyBar    a gold bar for an amount that can lose nicks (cuts=[(t, frac)]) and carry a label
    Check       a drawn tick mark (Bebas Neue has no check glyph)
    Ping        a signal sent from a point (a tap): a blue glow and two expanding rings
Written for L025 (stage 2):
    FeeMeter    ch2 C: an upright LED bar-graph part; a gold column rises to value / vmax (one scale), top_y()
    Footprint   ch3 D: an IC footprint with no part fitted (bare pads, dashed courtyard, silkscreen frame); a PartChip of
                the same x, y, w, h drops onto it
    Loupe       ch3 B: a magnifier on a bar's end: small ring, leader lines, a lens with the end magnified, the last frac lit
    PriceTag    ch2 F: a paper price tag on a string; its price bar's last frac (the swipe fee) lights blue at fee_t
    ShareBar    ch3 C: a gold bar whose share frac (from the left) lights blue (profit per $1 of revenue), part_x()
    Shine       ch3 B: a band of light that sweeps once across a rect (money flowing through a bar)
Written for L025 (stage 3):
    DelayLine   ch4 A: a serpentine delay line of day pads (one pad = one day); a blue bead runs it, pads light as it passes
    LedMatrix   ch4 B: a dot-matrix display part (rows x cols LEDs, one = one in 100); fills light the first n blue
    RateTrace   ch4 C: a rate history etched like a scope trace: year ticks, a dashed guide level, vias per year, the trace
                runs point to point in blue, each value appears at once on its point's time
    StackBar    ch4 F: a 100 % bar outline whose segments fill on their words ('lit', 'gold', 'dim'), seg_x(k)
    Ribbon      ch4 F: a copper pour (Sankey band) joining a segment of one bar to one of another, lit blue at lit_t
    LoopBus     ch5 C: a closed elliptical loop of three traces; arcs light in order with chevrons; gold beads run round
Written for L025 (stage 4):
    DecapChip   ch6 A: an IC whose lid comes off ("look inside"): pins, the lid's name, at open_t the cavity (gold seal ring,
                the die with bond wires) shows; die() = the rect for what is inside (a PadGrid with z above 39)
    ZoneGlow    the finale: zones outlined in signal blue, seen from far away (the stations a line is about)
    BusRun      the finale: a train of gold pads running the whole bus (board.point) from s0 to s1 over dur
Copied from films/L024_inflation/items.py (recoloured through the constants below): Strike, Rule, Arrow, Block,
Hatch, Shift, Bracket, Excerpt (typeset document excerpt on paper: a RECREATION), Marker, LitTxt, Ring.
All in world px, all with t_in / t_out and bounds(). Later stages: add new reusable items HERE (with a line in this
docstring), not in a chapter module.
"""
import math
import pathlib

import numpy as np
import skia
from engine import (SAMPLING, Item, clamp, color, draw_text, drop_anim, ease_in_out, ease_out_back, ease_out_cubic, paint,
                    paper_fill, partial_path, ramp, text_width)

import kit

HERE = pathlib.Path(__file__).resolve().parent

# ---------------------------------------------------------------- colours (the payment circuit)
MAT = (21, 25, 31)                 # the dark bench mat under the board (the end screen's right side)
MAT_HI = (30, 35, 43)
MASK = (18, 70, 46)                # green solder mask over bare laminate
MASK_DK = (12, 48, 32)             # a zone: a calm copper pour under the mask (darker, flat)
MASK_LIP = (34, 104, 68)           # the zone's raised edge (mask over the pour's edge)
TRACE = (30, 98, 62)               # copper under mask (the texture's traces)
TRACE_HI = (46, 124, 80)
BUS = (54, 142, 92)                # the bus's five traces (copper under mask, brighter)
BUS_HI = (92, 182, 126)
GOLD = (214, 176, 92)              # ENIG gold: pads, fingers, fiducials
GOLD_HI = (252, 226, 158)
GOLD_DK = (142, 108, 48)
TIN = (196, 200, 198)              # exposed via rings, part ends, chip pins
CHIP = (24, 26, 29)                # IC epoxy
CHIP_HI = (58, 62, 68)
ETCH = (186, 192, 194)             # laser-etched type on a chip
SILK = (238, 242, 232)             # white silkscreen
INK = SILK                         # type, plain figures
MUTE = (160, 192, 172)             # small labels, notes, sources (pale green-grey)
ACCENT = (74, 198, 255)            # THE accent: SIGNAL BLUE (a lit status LED)
ACCENT_FILL = (44, 156, 226)       # blue fills (bars, tags)
ACCENT_DEEP = (16, 92, 170)        # blue as TYPE on paper
ACCENT_GLOW = (150, 226, 255)
GHOST = (96, 146, 118)             # dashed skeletons, empty slots, unlit parts
PAPER = (242, 240, 230)            # paper slips (statements, excerpts)
PAPER_INK = (30, 34, 32)           # ink on paper
PAPER_MUTE = (126, 130, 124)       # grey rows / small type on paper
FIELD = MASK_DK                    # (names used by the copied items)
WINDOW = MASK_DK
RED = ACCENT

# ---------------------------------------------------------------- geometry (world px; 4K px at zoom 1)
ZONE_W, ZONE_H = 3800, 1760        # a station's zone (its content box 3600 x 1600 sits inside it)
CX, RY = 5200.0, 2700.0            # column pitch (chapter to chapter), row pitch (station to station)
NCOL, NROW = 6, 6
TURN_DY = 2700.0                   # the turn rows sit one pitch above row 0 and below row 5
Y_TOP, Y_BOT = -TURN_DY, (NROW - 1) * RY + TURN_DY
CHIP_W, CHIP_H = 3400, 1300        # a U chip (with its pins) / a J section header
BUS_N, BUS_W, BUS_GAP = 5, 30.0, 66.0    # the bus: five traces, each 30 wide, 66 apart (centre to centre)
EDGE = 3200.0                      # board margin beyond the outermost zones / chips
BOARD_R = 900.0                    # the board's corner radius
TEX_N, TEX_W = 4096, 8192.0        # texture image px, world px it covers
_TEX = {}


def _rgba_img(arr):
    return skia.Image.fromarray(np.ascontiguousarray(arr), colorType=skia.ColorType.kRGBA_8888_ColorType).withDefaultMipmaps()


def _periodic_noise(n, sigma, seed):
    """Smooth tileable noise (n x n), unit variance (from L022 / L024)."""
    rng = np.random.default_rng(seed)
    f = np.fft.fft2(rng.standard_normal((n, n)))
    k = np.fft.fftfreq(n)
    kx, ky = np.meshgrid(k, k)
    f *= np.exp(-(kx ** 2 + ky ** 2) * (2 * math.pi * sigma) ** 2 / 2)
    out = np.real(np.fft.ifft2(f))
    return (out - out.mean()) / (out.std() + 1e-9)


def grain_tex():
    """512 x 512 tileable grey grain (alpha only): mask and mat texture, tinted by the paint."""
    if "grain" not in _TEX:
        n = 512
        rng = np.random.default_rng(31)
        v = _periodic_noise(n, 9, 5) * 1.0 + _periodic_noise(n, 2.2, 6) * 0.7 + rng.standard_normal((n, n)) * 0.9
        v = np.clip(128 + v * 26, 0, 255).astype(np.uint8)
        arr = np.dstack([v, v, v, np.full((n, n), 255, np.uint8)])
        _TEX["grain"] = _rgba_img(arr)
    return _TEX["grain"]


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


def _font(size):
    tf = _TEX.get("tf")
    if tf is None:
        p = HERE / "fonts" / "cond.ttf"
        tf = skia.Typeface.MakeFromFile(str(p)) if p.exists() else skia.Typeface("DejaVu Sans")
        _TEX["tf"] = tf
    f = skia.Font(tf, size); f.setEdging(skia.Font.Edging.kAntiAlias)
    return f


def pcb_tex():
    """The board's texture: one 4096 px image covering 8192 world px that WRAPS (every element near an edge is drawn
    again on the far side), so tiling shows no seams. Solder mask with a faint glass weave, copper traces under the
    mask (single routes and parallel groups with 45-degree bends), tented and tinned vias, small parts (resistors,
    capacitors, SOIC / QFN chips) with white silkscreen outlines and labels, gold test points. Deterministic."""
    if "pcb" in _TEX:
        return _TEX["pcb"]
    n = TEX_N
    rng = np.random.default_rng(2025)
    # the mask + glass weave (numpy: tileable noise, a fine diagonal weave)
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    weave = (np.sin((xx + yy) * (2 * math.pi / 16.0)) * np.sin((xx - yy) * (2 * math.pi / 16.0))) * 0.5
    nz = _periodic_noise(n // 4, 6, 11)
    nz = np.kron(nz, np.ones((4, 4), np.float32))
    base = np.array(MASK, np.float32)
    shade = 1.0 + 0.035 * nz + 0.018 * weave
    arr = np.clip(base[None, None, :] * shade[..., None], 0, 255).astype(np.uint8)
    arr = np.dstack([arr, np.full((n, n), 255, np.uint8)])
    del yy, xx, weave, nz, shade
    surf = skia.Surface(n, n)
    c = surf.getCanvas()
    c.drawImage(skia.Image.fromarray(np.ascontiguousarray(arr), colorType=skia.ColorType.kRGBA_8888_ColorType), 0, 0)
    del arr

    def wrapped(bbox, fn):
        l, t, r, b = bbox
        for dx in (-n, 0, n):
            for dy in (-n, 0, n):
                if r + dx < 0 or l + dx > n or b + dy < 0 or t + dy > n:
                    continue
                c.save(); c.translate(dx, dy); fn(); c.restore()

    G = 32.0
    dirs = [(1, 0), (0, 1), (-1, 0), (0, -1), (1, 1), (1, -1), (-1, 1), (-1, -1)]
    vias = []

    def route(x, y, d, nseg):
        pts = [(x, y)]
        for _ in range(nseg):
            steps = int(rng.integers(2, 9))
            x += dirs[d][0] * G * steps; y += dirs[d][1] * G * steps
            pts.append((x, y))
            turn = rng.choice([-1, 1])
            d = dirs.index(_rot45(dirs[d], turn)) if rng.random() < 0.85 else d
        return pts

    def _path(pts):
        p = skia.Path(); p.moveTo(*pts[0])
        for q in pts[1:]:
            p.lineTo(*q)
        return p

    def trace(pts, w, rgb=TRACE, hi=TRACE_HI):
        xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
        bb = (min(xs) - w * 3, min(ys) - w * 3, max(xs) + w * 3, max(ys) + w * 3)
        path = _path(pts)
        pr = paint(rgb, 1.0, stroke=w); pr.setStrokeJoin(skia.Paint.kRound_Join); pr.setStrokeCap(skia.Paint.kRound_Cap)
        ph = paint(hi, 0.55, stroke=max(1.0, w * 0.28)); ph.setStrokeJoin(skia.Paint.kRound_Join)
        ph.setStrokeCap(skia.Paint.kRound_Cap)

        def fn():
            c.drawPath(path, pr)
            c.save(); c.translate(-w * 0.22, -w * 0.22); c.drawPath(path, ph); c.restore()
        wrapped(bb, fn)

    # parallel groups (little buses)
    for gi in range(70):
        x = float(rng.integers(0, n // G)) * G; y = float(rng.integers(0, n // G)) * G
        d = int(rng.integers(0, 4))
        pts = route(x, y, d, int(rng.integers(2, 6)))
        k = int(rng.integers(3, 9)); w = float(rng.choice([5.0, 6.0, 8.0])); sp = w + float(rng.choice([7.0, 9.0, 12.0]))
        for j in range(k):
            off = _offset(pts, (j - (k - 1) / 2) * sp)
            trace(off, w)
            vias.append((off[0], 0.5)); vias.append((off[-1], 0.5))
    # single routes
    for gi in range(420):
        x = float(rng.integers(0, n // G)) * G; y = float(rng.integers(0, n // G)) * G
        pts = route(x, y, int(rng.integers(0, 8)), int(rng.integers(1, 5)))
        w = float(rng.choice([5.0, 6.0, 8.0, 10.0, 14.0], p=[0.25, 0.3, 0.25, 0.12, 0.08]))
        trace(pts, w)
        vias.append((pts[0], 0.65)); vias.append((pts[-1], 0.65))
    # vias at route ends (some tented: a mask dome; some tinned: a silver ring and a hole)
    for (vx, vy), ptin in vias:
        r = float(rng.choice([7.0, 9.0, 11.0]))
        tinned = rng.random() < ptin * 0.6

        def fn(vx=vx, vy=vy, r=r, tinned=tinned):
            if tinned:
                c.drawCircle(vx, vy, r * 1.25, paint(TIN, 0.95))
                c.drawCircle(vx, vy, r * 0.55, paint((14, 22, 18), 1.0))
            else:
                c.drawCircle(vx, vy, r * 1.2, paint(TRACE_HI, 0.9))
                c.drawCircle(vx, vy, r * 0.55, paint((20, 60, 40), 1.0))
        wrapped((vx - 30, vy - 30, vx + 30, vy + 30), fn)
    # stitching via fields
    for fi in range(14):
        x0 = float(rng.integers(0, n)); y0 = float(rng.integers(0, n))
        cols, rows = int(rng.integers(4, 12)), int(rng.integers(3, 8))
        for i in range(cols):
            for j in range(rows):
                vx, vy = x0 + i * 44, y0 + j * 44

                def fn(vx=vx, vy=vy):
                    c.drawCircle(vx, vy, 8, paint(TRACE_HI, 0.85)); c.drawCircle(vx, vy, 3.5, paint((20, 58, 38), 1.0))
                wrapped((vx - 20, vy - 20, vx + 20, vy + 20), fn)
    # small parts with silkscreen
    font = _font(15)
    labels = {"R": 0, "C": 0, "U": 0, "D": 0, "TP": 0}
    taken = []
    for pi in range(380):
        x = float(rng.integers(0, n)); y = float(rng.integers(0, n))
        if any(abs(x - qx) < 170 and abs(y - qy) < 150 for qx, qy in taken):
            continue
        taken.append((x, y))
        kind = rng.choice(["R", "C", "U", "Q", "D", "TP"], p=[0.38, 0.3, 0.1, 0.06, 0.06, 0.1])
        rot = float(rng.choice([0.0, 90.0]))
        lab_k = {"Q": "U"}.get(kind, kind)
        labels[lab_k] = labels.get(lab_k, 0) + 1
        lab = f"{lab_k}{labels[lab_k] + int(rng.integers(0, 40))}"

        def fn(x=x, y=y, kind=kind, rot=rot, lab=lab):
            c.save(); c.translate(x, y); c.rotate(rot)
            sp = paint(SILK, 0.78, stroke=2.2)
            if kind in ("R", "C", "D"):
                w, h = (34, 17) if kind != "D" else (40, 20)
                body = {"R": (30, 30, 32), "C": (168, 134, 88), "D": (36, 36, 40)}[kind]
                c.drawRect(skia.Rect.MakeXYWH(-w / 2 - 4, -h / 2 - 2, w + 8, h + 4), paint((10, 30, 20), 0.5))
                c.drawRect(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), paint(body, 1.0))
                c.drawRect(skia.Rect.MakeXYWH(-w / 2, -h / 2, 7, h), paint(TIN, 1.0))
                c.drawRect(skia.Rect.MakeXYWH(w / 2 - 7, -h / 2, 7, h), paint(TIN, 1.0))
                if kind == "D":
                    c.drawRect(skia.Rect.MakeXYWH(-w / 2 + 9, -h / 2, 4, h), paint(SILK, 0.8))
                c.drawRect(skia.Rect.MakeXYWH(-w / 2 - 7, -h / 2 - 6, w + 14, h + 12), sp)
                c.save(); c.rotate(-rot); draw_lab(lab, 0, -h / 2 - 12 if rot == 0 else -w / 2 - 12); c.restore()
            elif kind in ("U", "Q"):
                if kind == "U":
                    w, h, npin = 96, 64, 5
                    c.drawRect(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), paint(CHIP, 1.0))
                    for i in range(npin):
                        px = -w / 2 + (i + 0.5) * w / npin
                        c.drawRect(skia.Rect.MakeXYWH(px - 4, -h / 2 - 12, 8, 12), paint(TIN, 1.0))
                        c.drawRect(skia.Rect.MakeXYWH(px - 4, h / 2, 8, 12), paint(TIN, 1.0))
                    c.drawCircle(-w / 2 + 12, -h / 2 + 12, 5, paint(CHIP_HI, 1.0))
                else:
                    w = h = 70
                    c.drawRect(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), paint(CHIP, 1.0))
                    for i in range(6):
                        q = -w / 2 + (i + 0.5) * w / 6
                        for (ax, ay, bw, bh) in ((q - 3, -h / 2 - 7, 6, 7), (q - 3, h / 2, 6, 7), (-w / 2 - 7, q - 3, 7, 6), (w / 2, q - 3, 7, 6)):
                            c.drawRect(skia.Rect.MakeXYWH(ax, ay, bw, bh), paint(TIN, 1.0))
                c.drawRect(skia.Rect.MakeXYWH(-w / 2 - 18, -h / 2 - 20, w + 36, h + 40), sp)
                c.drawCircle(-w / 2 - 26, -h / 2 - 26, 4, paint(SILK, 0.8))
                c.save(); c.rotate(-rot); draw_lab(lab, 0, -h / 2 - 30 if rot == 0 else -w / 2 - 30); c.restore()
            else:   # a gold test point
                c.drawCircle(0, 0, 13, paint(GOLD, 1.0)); c.drawCircle(-3, -3, 6, paint(GOLD_HI, 0.6))
                c.drawCircle(0, 0, 21, sp)
                draw_lab(lab, 0, -30)
            c.restore()

        def draw_lab(s, lx, ly):
            tw = font.measureText(s)
            c.drawString(s, lx - tw / 2, ly, font, paint(SILK, 0.8))
        wrapped((x - 80, y - 80, x + 80, y + 80), fn)
    img = surf.makeImageSnapshot().withDefaultMipmaps()
    _TEX["pcb"] = img
    return img


def _rot45(d, s):
    dirs = [(1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0), (-1, -1), (0, -1), (1, -1)]
    return dirs[(dirs.index(d) + s) % 8]


def _offset(pts, o):
    """A polyline shifted sideways by o (miter joins): the lanes of a parallel group."""
    out = []
    for i, (x, y) in enumerate(pts):
        nx = ny = 0.0
        for a, b in ((pts[i - 1], pts[i]) if i > 0 else (None, None), (pts[i], pts[i + 1]) if i < len(pts) - 1 else (None, None)):
            if a is None:
                continue
            dx, dy = b[0] - a[0], b[1] - a[1]; L_ = math.hypot(dx, dy) or 1
            nx += -dy / L_; ny += dx / L_
        L2 = math.hypot(nx, ny) or 1
        nx, ny = nx / L2, ny / L2
        k = 1.0
        if 0 < i < len(pts) - 1:
            dx, dy = pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]; L_ = math.hypot(dx, dy) or 1
            k = 1.0 / max(0.5, abs(nx * (-dy / L_) + ny * (dx / L_)))
        out.append((x + nx * o * k, y + ny * o * k))
    return out


# ====================================================================== the board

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


class Circuit(Item):
    """THE PAYMENT CIRCUIT, the whole world: the bench mat, the board (texture, edge, mounting holes, gold edge fingers,
    the legend), the BUS (five traces on a meander through every zone; the part the camera has travelled glows SIGNAL
    BLUE, its head a bright pulse while the camera glides), the ZONES (stations), the U chips' bodies (their payoffs
    are etched by ChipMark) and the J section headers (their LEDs lit by SectionLit).
    Circuit(zones=[(x, y, label)], chips=[(x, y, label)], sections=[(x, y, numeral, title, sub, label)], bus=[(x, y)],
            extent=(l, t, r, b), legend="...")
    Set .film = film (scene.py does) for the lit bus. base(c, res, rect, t) draws the plain board inside rect."""
    z = -90

    def __init__(self, zones, chips, sections, bus, extent, legend=""):
        super().__init__(-1.0, None, None, False)
        self.zones, self.chips, self.sections, self.bus, self.extent, self.legend = zones, chips, sections, bus, extent, legend
        self.cum = _poly_len(bus)
        self.lanes = [_offset(bus, (j - (BUS_N - 1) / 2) * BUS_GAP) for j in range(BUS_N)]
        self.lane_cum = [_poly_len(ln) for ln in self.lanes]
        self.film = None
        self._ts = self._s = None
        l, t, r, b = extent
        self.rect = skia.Rect.MakeLTRB(l, t, r, b)
        self.rrect = skia.RRect.MakeRectXY(self.rect, BOARD_R, BOARD_R)

    # ---------------------------------------------------------------- the bus as a path
    def point(self, s):
        return _poly_point(self.bus, self.cum, s)

    def project(self, x, y):
        """arc length of the bus point nearest to (x, y)"""
        best, bs = 1e30, 0.0
        for i in range(len(self.bus) - 1):
            (x0, y0), (x1, y1) = self.bus[i], self.bus[i + 1]
            dx, dy = x1 - x0, y1 - y0
            L2 = dx * dx + dy * dy or 1.0
            u = clamp(((x - x0) * dx + (y - y0) * dy) / L2)
            px, py = x0 + dx * u, y0 + dy * u
            d = (px - x) ** 2 + (py - y) ** 2
            if d < best:
                best, bs = d, self.cum[i] + u * math.sqrt(L2)
        return bs

    def lit_s(self, t):
        """How far along the bus the signal has travelled at t: the camera's progress (its nearest bus point, never
        going back). Sampled once per process from the camera path, every 0.05 s."""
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
        k = res.screen_scale                                  # screen px per world px
        # 1. the bench mat (everything off the board)
        if not self.rect.contains(rect):
            c.drawRect(rect, paint(MAT, 1.0))
            gp = paint(MAT_HI, 0.10); gp.setBlendMode(skia.BlendMode.kOverlay)
            _tile(c, grain_tex(), rect, 1400.0, gp)
            if shadow:
                c.drawRRect(skia.RRect.MakeRectXY(self.rect.makeOffset(90, 140), BOARD_R, BOARD_R),
                            paint((0, 0, 0), 0.55, blur=260))
        if not skia.Rect.Intersects(rect, self.rect):
            return
        # 2. the board: solder mask texture, clipped to the board's outline
        c.save()
        c.clipRRect(self.rrect, skia.ClipOp.kIntersect, True)
        r2 = skia.Rect.MakeLTRB(max(rect.left(), self.rect.left()), max(rect.top(), self.rect.top()),
                                min(rect.right(), self.rect.right()), min(rect.bottom(), self.rect.bottom()))
        _tile(c, pcb_tex(), r2, TEX_W, skia.Paint(), off=(self.rect.left(), self.rect.top()))
        # 3. the bus: five traces (copper under the mask), then the lit part
        self._bus(c, res, r2, t, k)
        # 4. zones, chips, sections
        for (zx, zy, lab) in self.zones:
            if skia.Rect.Intersects(r2, skia.Rect.MakeXYWH(zx - ZONE_W / 2 - 400, zy - ZONE_H / 2 - 400, ZONE_W + 800, ZONE_H + 800)):
                self._zone(c, res, zx, zy, lab, t, k)
        for (ux, uy, lab) in self.chips:
            if skia.Rect.Intersects(r2, skia.Rect.MakeXYWH(ux - CHIP_W / 2 - 300, uy - CHIP_H / 2 - 300, CHIP_W + 600, CHIP_H + 600)):
                self._chip(c, res, ux, uy, lab, k)
        for sec in self.sections:
            sx, sy = sec[0], sec[1]
            if skia.Rect.Intersects(r2, skia.Rect.MakeXYWH(sx - CHIP_W / 2 - 300, sy - CHIP_H / 2 - 300, CHIP_W + 600, CHIP_H + 600)):
                self._section(c, res, *sec)
        self._edge(c, res, r2, k)
        c.restore()
        # the board's cut edge (FR4) and a thin bevel
        c.drawRRect(self.rrect, paint((168, 176, 128), 0.85, stroke=max(26.0, 1.6 / max(k, 1e-6))))
        c.drawRRect(skia.RRect.MakeRectXY(self.rect.makeInset(40, 40), BOARD_R - 40, BOARD_R - 40),
                    paint((70, 150, 104), 0.35, stroke=max(14.0, 0.8 / max(k, 1e-6))))

    def _bus(self, c, res, r2, t, k):
        grow = skia.Rect.MakeLTRB(r2.left() - 600, r2.top() - 600, r2.right() + 600, r2.bottom() + 600)
        pts_bb = skia.Rect.MakeLTRB(min(p[0] for p in self.bus) - 400, min(p[1] for p in self.bus) - 400,
                                    max(p[0] for p in self.bus) + 400, max(p[1] for p in self.bus) + 400)
        if not skia.Rect.Intersects(grow, pts_bb):
            return
        w = max(BUS_W, 1.2 / max(k, 1e-6))
        for ln in self.lanes:
            path = _poly_path(ln)
            p = paint(BUS, 1.0, stroke=w); p.setStrokeJoin(skia.Paint.kMiter_Join)
            c.drawPath(path, p)
            c.save(); c.translate(-w * 0.25, -w * 0.25)
            ph = paint(BUS_HI, 0.45, stroke=max(6.0, w * 0.25)); ph.setStrokeJoin(skia.Paint.kMiter_Join)
            c.drawPath(path, ph); c.restore()
        if t is None or self.film is None:
            return
        s = self.lit_s(t)
        if s <= 1:
            return
        glow = paint(ACCENT, 0.30, stroke=w * 11, blur=w * 3.5); glow.setStrokeJoin(skia.Paint.kRound_Join)
        c.drawPath(_poly_path(self.bus, 0, s, self.cum), glow)
        for j, ln in enumerate(self.lanes):
            sj = s / self.cum[-1] * self.lane_cum[j][-1]
            a = (0.95, 0.75, 1.0, 0.75, 0.95)[j]
            p = paint(ACCENT if j == 2 else ACCENT_FILL, a, stroke=w); p.setStrokeJoin(skia.Paint.kMiter_Join)
            c.drawPath(_poly_path(ln, 0, sj, self.lane_cum[j]), p)
        core = paint(ACCENT_GLOW, 0.9, stroke=w * 0.45); core.setStrokeJoin(skia.Paint.kMiter_Join)
        c.drawPath(_poly_path(self.lanes[2], 0, s / self.cum[-1] * self.lane_cum[2][-1], self.lane_cum[2]), core)
        # the head: a bright pulse while the signal moves
        v = s - self.lit_s(t - 0.3)
        if v > 60:
            hx, hy = self.point(s)
            a = clamp((v - 60) / 500.0)
            R = 520.0
            g = skia.GradientShader.MakeRadial(skia.Point(hx, hy), R, [color(ACCENT_GLOW, 0.85 * a), color(ACCENT, 0.35 * a),
                                                                       color(ACCENT, 0.0)], [0.0, 0.35, 1.0])
            hp = skia.Paint(); hp.setShader(g); hp.setBlendMode(skia.BlendMode.kScreen)
            c.drawCircle(hx, hy, R, hp)

    def _zone(self, c, res, zx, zy, lab, t, k):
        R = skia.Rect.MakeXYWH(zx - ZONE_W / 2, zy - ZONE_H / 2, ZONE_W, ZONE_H)
        rr = skia.RRect.MakeRectXY(R, 46, 46)
        c.drawRRect(skia.RRect.MakeRectXY(R.makeOutset(26, 26), 66, 66), paint(MASK_LIP, 0.9))     # the pour's raised edge
        c.drawRRect(rr, paint(MASK_DK, 1.0))
        gp = paint(MASK, 0.10); gp.setBlendMode(skia.BlendMode.kOverlay)
        c.save(); c.clipRRect(rr, skia.ClipOp.kIntersect, True)
        _tile(c, grain_tex(), R, 900.0, gp)
        # soft key light from the top left, and a darker bottom right (the mask's gloss)
        g = skia.GradientShader.MakeLinear([skia.Point(R.left(), R.top()), skia.Point(R.right(), R.bottom())],
                                           [color((255, 255, 255), 0.045), color((255, 255, 255), 0.0), color((0, 0, 0), 0.10)],
                                           [0.0, 0.5, 1.0])
        lp = skia.Paint(); lp.setShader(g); c.drawRect(R, lp)
        c.restore()
        # silkscreen: the zone's outline with heavier corner marks
        sw = max(8.0, 1.0 / max(k, 1e-6))
        sp = paint(SILK, 0.55, stroke=sw)
        c.drawRRect(skia.RRect.MakeRectXY(R.makeOutset(60, 60), 70, 70), sp)
        cp = paint(SILK, 0.9, stroke=sw * 2.2); cp.setStrokeCap(skia.Paint.kSquare_Cap)
        L_ = 190
        for (cx_, cy_, dx, dy) in ((R.left() - 60, R.top() - 60, 1, 1), (R.right() + 60, R.top() - 60, -1, 1),
                                   (R.left() - 60, R.bottom() + 60, 1, -1), (R.right() + 60, R.bottom() + 60, -1, -1)):
            c.drawLine(cx_, cy_, cx_ + dx * L_, cy_, cp); c.drawLine(cx_, cy_, cx_, cy_ + dy * L_, cp)
        # fiducials just outside two corners; the connector pads where the bus enters and leaves
        for (fx, fy) in ((R.left() - 250, R.top() - 250), (R.right() + 250, R.bottom() + 250)):
            c.drawCircle(fx, fy, 78, paint((10, 32, 22), 1.0))
            c.drawCircle(fx, fy, 34, paint(GOLD, 1.0)); c.drawCircle(fx - 8, fy - 8, 14, paint(GOLD_HI, 0.6))
        lit = self.lit_s(t) if (t is not None and self.film is not None) else -1
        s_here = self.project(zx, zy)
        for side in (-1, 1):
            ey = zy + side * (ZONE_H / 2 + 150)
            on = lit >= s_here + side * (ZONE_H / 2 + 150) - 10 if lit >= 0 else False
            for j in range(BUS_N):
                px = zx + (j - (BUS_N - 1) / 2) * BUS_GAP
                c.drawRoundRect(skia.Rect.MakeXYWH(px - 24, ey - 90, 48, 180), 10, 10, paint(GOLD, 1.0))
                c.drawRoundRect(skia.Rect.MakeXYWH(px - 24, ey - 90, 16, 180), 8, 8, paint(GOLD_HI, 0.45))
                if on:
                    c.drawRoundRect(skia.Rect.MakeXYWH(px - 24, ey - 90, 48, 180), 10, 10, paint(ACCENT, 0.55))
            c.drawRect(skia.Rect.MakeXYWH(zx - 260, ey - 130, 520, 260), paint(SILK, 0.55, stroke=sw))

    def _chip(self, c, res, x, y, lab, k):
        bw, bh = CHIP_W - 400, CHIP_H - 300
        R = skia.Rect.MakeXYWH(x - bw / 2, y - bh / 2, bw, bh)
        # pins (gull wings) on all four sides
        pp = paint(TIN, 1.0); ph = paint((240, 244, 242), 0.5)
        n_tb, n_lr = 34, 9
        for i in range(n_tb):
            px = R.left() + (i + 0.5) * bw / n_tb
            for (yy, hh) in ((R.top() - 160, 160), (R.bottom(), 160)):
                c.drawRect(skia.Rect.MakeXYWH(px - 17, yy, 34, hh), pp)
                c.drawRect(skia.Rect.MakeXYWH(px - 17, yy, 10, hh), ph)
        for i in range(n_lr):
            py = R.top() + (i + 0.5) * bh / n_lr
            for (xx, ww) in ((R.left() - 160, 160), (R.right(), 160)):
                c.drawRect(skia.Rect.MakeXYWH(xx, py - 17, ww, 34), pp)
        c.drawRect(R.makeOffset(40, 60), paint((0, 0, 0), 0.5, blur=60))
        c.drawRoundRect(R, 30, 30, paint(CHIP, 1.0))
        g = skia.GradientShader.MakeLinear([skia.Point(R.left(), R.top()), skia.Point(R.right(), R.bottom())],
                                           [color(CHIP_HI, 0.55), color(CHIP, 0.0), color((0, 0, 0), 0.3)], [0.0, 0.45, 1.0])
        lp = skia.Paint(); lp.setShader(g); c.drawRoundRect(R, 30, 30, lp)
        c.drawRoundRect(R.makeInset(26, 26), 20, 20, paint(CHIP_HI, 0.45, stroke=8))
        c.drawCircle(R.left() + 120, R.top() + 120, 46, paint((8, 9, 10), 1.0))
        c.drawCircle(R.left() + 112, R.top() + 112, 46, paint(CHIP_HI, 0.25, stroke=6))
        sw = max(8.0, 1.0 / max(k, 1e-6))
        c.drawRect(R.makeOutset(250, 250), paint(SILK, 0.5, stroke=sw))
        draw_text(c, res, lab, R.left() - 250, R.top() - 300, 120, "cond", SILK, 0.75, 0.08, "left")

    def _section(self, c, res, x, y, numeral, title, sub, lab):
        R = skia.Rect.MakeXYWH(x - CHIP_W / 2, y - CHIP_H / 2, CHIP_W, CHIP_H)
        c.drawRoundRect(R, 40, 40, paint(MASK_DK, 0.92))
        sp = paint(SILK, 0.75, stroke=12)
        c.drawRoundRect(R, 40, 40, sp)
        c.drawRoundRect(R.makeInset(40, 40), 26, 26, paint(SILK, 0.35, stroke=6))
        draw_text(c, res, numeral, R.left() + 200, y + 200, 560, "cond", SILK, 0.92, 0.02, "left")
        nx = R.left() + 200 + text_width(res, numeral, 560, "cond", 0.02) + 160
        tsz = min(250, kit.fit(res, title, R.right() - 180 - nx, "cond", 0.04))
        draw_text(c, res, title, nx, y + 10, tsz, "cond", SILK, 0.95, 0.04, "left")
        ssz = min(110, kit.fit(res, sub, R.right() - 180 - nx, "cond", 0.08))
        draw_text(c, res, sub, nx, y + 190, ssz, "cond", MUTE, 0.9, 0.08, "left")
        for i in range(10):                                     # test pads along the bottom
            px = R.left() + 300 + i * 290
            c.drawRoundRect(skia.Rect.MakeXYWH(px, R.bottom() - 200, 130, 90), 14, 14, paint(GOLD, 1.0))
        # the status LED (dark until SectionLit)
        lx, ly = R.right() - 260, R.top() + 230
        c.drawRoundRect(skia.Rect.MakeXYWH(lx - 110, ly - 70, 220, 140), 18, 18, paint((214, 218, 210), 0.95))
        c.drawCircle(lx, ly, 52, paint((70, 90, 100), 1.0))
        draw_text(c, res, lab, R.left() + 60, R.top() - 70, 110, "cond", SILK, 0.75, 0.08, "left")

    def _edge(self, c, res, r2, k):
        l, t, r, b = self.extent
        # mounting holes
        for (hx, hy) in ((l + 1150, t + 1150), (r - 1150, t + 1150), (l + 1150, b - 1150), (r - 1150, b - 1150)):
            if skia.Rect.Intersects(r2, skia.Rect.MakeXYWH(hx - 600, hy - 600, 1200, 1200)):
                c.drawCircle(hx, hy, 460, paint(GOLD_DK, 1.0)); c.drawCircle(hx, hy, 400, paint(GOLD, 1.0))
                c.drawCircle(hx - 40, hy - 40, 330, paint(GOLD_HI, 0.25))
                c.drawCircle(hx, hy, 250, paint(MAT, 1.0)); c.drawCircle(hx, hy, 560, paint(SILK, 0.5, stroke=14))
        # gold edge fingers along the bottom edge
        fx0, fx1 = l + (r - l) * 0.30, l + (r - l) * 0.70
        if skia.Rect.Intersects(r2, skia.Rect.MakeLTRB(fx0 - 200, b - 1400, fx1 + 200, b)):
            n = 64
            for i in range(n):
                fx = fx0 + (i + 0.5) * (fx1 - fx0) / n
                c.drawRoundRect(skia.Rect.MakeXYWH(fx - 70, b - 1100, 140, 1000), 30, 30, paint(GOLD, 1.0))
                c.drawRoundRect(skia.Rect.MakeXYWH(fx - 70, b - 1100, 40, 1000), 20, 20, paint(GOLD_HI, 0.4))
        # the legend in silkscreen along the bottom edge (left)
        if self.legend and skia.Rect.Intersects(r2, skia.Rect.MakeLTRB(l, b - 1500, l + (r - l) * 0.3, b)):
            draw_text(c, res, self.legend, l + 2400, b - 560, 230, "cond", SILK, 0.8, 0.1, "left")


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
    """Lets an old cluster sink back into its zone: the plain board drawn over a world rect at `strength` (0.6-0.9);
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


# ====================================================================== the turn's signs

class Etch(Item):
    """A laser strike on a chip or a section header: a white-blue flash over the shape and an expanding blue ring,
    a stamp sound and a small shake. Etch(x, y, w, h, t_in, flash=0.5)  (flash: the white's strength)"""
    z = 74

    def __init__(self, x, y, w, h, t_in, t_out=None, sfx=True, shake=True, flash=0.5):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.w, self.h, self.shake, self.flash = x, y, w, h, shake, flash

    def visible(self, t):
        return self.t_in - 0.01 <= t < self.t_in + 0.8

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def cues(self):
        return [("stamp", self.t_in, 0.65, {})] if self.sfx else []

    def shakes(self):
        return [(self.t_in + 0.03, 5, 0.22)] if self.shake else []

    def draw(self, c, res, t):
        u = ramp(t, self.t_in, 0.6)
        if u <= 0 or u >= 1:
            return
        fl = (1 - u) ** 2
        r = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        p = paint((230, 246, 255), self.flash * fl); p.setBlendMode(skia.BlendMode.kScreen)
        c.drawRoundRect(r, 50, 50, p)
        s = 1 + 0.22 * ease_out_cubic(u)
        rr = skia.Rect.MakeXYWH(self.x - self.w * s / 2, self.y - self.h * s / 2, self.w * s, self.h * s)
        c.drawRoundRect(rr, 80, 80, paint(ACCENT_GLOW, 0.55 * fl, stroke=26))


class ChipMark(Item):
    """The chapter's payoff laser-etched into its U chip: a small kicker, the line (bright etch) and the accent line
    (signal blue), etched at t_in (a scan line sweeps, scale 1.04 -> 1). ChipMark(x, y, t_in, kicker, line, accent)"""
    z = 64

    def __init__(self, x, y, t_in, kicker="", line="", accent="", accent_t=None, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.kicker, self.line, self.accent, self.accent_t = x, y, kicker, line, accent, accent_t
        self.w, self.h = CHIP_W - 400, CHIP_H - 300

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def cues(self):
        return [("stamp", self.t_in, 0.7, {})] if self.sfx else []

    def shakes(self):
        return [(self.t_in + 0.04, 6, 0.25)]

    def texts_for_check(self, res):
        return [(self.kicker, 96, "cond", (self.x, self.y - self.h / 2 + 200)),
                (self.line, min(210, kit.fit(res, self.line, self.w * 0.86, "cond", 0.04)), "cond", (self.x, self.y + 60)),
                (self.accent, min(190, kit.fit(res, self.accent, self.w * 0.86, "cond", 0.04)), "cond", (self.x, self.y + 330))]

    def check_rect(self, res):
        return (self.x - self.w / 2, self.y - self.h / 2, self.x + self.w / 2, self.y + self.h / 2), "ChipMark"

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.08)
        if a <= 0:
            return
        s = 1.04 - 0.04 * ease_out_cubic(ramp(t, self.t_in, 0.2))
        c.save(); c.translate(self.x, self.y); c.scale(s, s)
        w = self.w
        draw_text(c, res, self.kicker, 0, -self.h / 2 + 200, 96, "cond", ETCH, 0.85 * a, 0.16, "center")
        c.drawLine(-w * 0.3, -self.h / 2 + 260, w * 0.3, -self.h / 2 + 260, paint(ETCH, 0.4 * a, stroke=6))
        sz = min(210, kit.fit(res, self.line, w * 0.86, "cond", 0.04))
        draw_text(c, res, self.line, 0, 60, sz, "cond", (226, 230, 230), a, 0.04, "center")
        aa = a if self.accent_t is None else a * ramp(t, self.accent_t, 0.3)
        if aa > 0:
            sz2 = min(190, kit.fit(res, self.accent, w * 0.86, "cond", 0.04))
            draw_text(c, res, self.accent, 0, 330, sz2, "cond", ACCENT, aa, 0.04, "center")
        c.restore()
        u = ramp(t, self.t_in, 0.45)
        if 0 < u < 1:                                               # the laser's scan line
            yy = self.y - self.h / 2 + self.h * u
            p = paint(ACCENT_GLOW, 0.7 * (1 - u)); p.setBlendMode(skia.BlendMode.kScreen)
            c.drawRect(skia.Rect.MakeXYWH(self.x - self.w / 2, yy - 18, self.w, 36), p)


class SectionLit(Item):
    """A J section header lights up as the next chapter starts: its status LED glows signal blue and its numeral turns
    blue. SectionLit(x, y, t_in, numeral) (x, y = the header's centre; the numeral is redrawn in blue over the silk)."""
    z = 64

    def __init__(self, x, y, t_in, numeral, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.numeral = x, y, numeral

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - CHIP_W, self.y - CHIP_H, CHIP_W * 2, CHIP_H * 2)

    def cues(self):
        return [("pop", self.t_in, 0.5, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.12)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x - CHIP_W / 2, self.y - CHIP_H / 2, CHIP_W, CHIP_H)
        draw_text(c, res, self.numeral, R.left() + 200, self.y + 200, 560, "cond", ACCENT, a, 0.02, "left")
        lx, ly = R.right() - 260, R.top() + 230
        _glow(c, lx, ly, 52, a)
        fl = (1 - ramp(t, self.t_in, 0.5)) ** 2
        if fl > 0:
            c.drawRoundRect(R.makeOutset(30 + 200 * (1 - fl), 30 + 200 * (1 - fl)), 60, 60, paint(ACCENT_GLOW, 0.5 * fl, stroke=22))


def _glow(c, x, y, r, a, rgb=ACCENT):
    """A lit LED lens: a bright core and a soft halo (screen blend)."""
    g = skia.GradientShader.MakeRadial(skia.Point(x, y), r * 4.2, [color(ACCENT_GLOW, 0.9 * a), color(rgb, 0.45 * a),
                                                                   color(rgb, 0.0)], [0.0, 0.25, 1.0])
    p = skia.Paint(); p.setShader(g); p.setBlendMode(skia.BlendMode.kScreen)
    c.drawCircle(x, y, r * 4.2, p)
    c.drawCircle(x, y, r, paint(rgb, a))
    c.drawCircle(x - r * 0.25, y - r * 0.25, r * 0.45, paint((235, 250, 255), 0.85 * a))


# ====================================================================== the unit: ONE GOLD PAD = $1 BILLION

def draw_pad(c, x, y, w, style, a, f0=0.0, f1=1.0):
    """One pad (top-left x, y; side w), the part from f0 to f1 of its width in `style`:
    'gold' (a solid ENIG pad), 'lit' (signal blue), 'dim' (dull gold), 'ghost' (a dashed slot waiting),
    'hollow' (money that went elsewhere: a dashed blue outline, a faint blue fill)."""
    if a <= 0 or f1 <= f0:
        return
    r = w * 0.14
    full = skia.Rect.MakeXYWH(x, y, w, w)
    part = skia.Rect.MakeLTRB(x + w * f0, y, x + w * f1, y + w)
    c.save(); c.clipRect(part.makeOutset(0.5, w * 0.2))
    if style in ("gold", "lit", "dim"):
        body = {"gold": GOLD, "lit": ACCENT_FILL, "dim": (104, 96, 62)}[style]
        hi = {"gold": GOLD_HI, "lit": ACCENT_GLOW, "dim": (140, 130, 90)}[style]
        dk = {"gold": GOLD_DK, "lit": (20, 90, 150), "dim": (70, 64, 40)}[style]
        c.drawRoundRect(full, r, r, paint(dk, a))
        c.drawRoundRect(skia.Rect.MakeXYWH(x, y, w * 0.94, w * 0.94), r, r, paint(body, a))
        c.drawRoundRect(skia.Rect.MakeXYWH(x + w * 0.1, y + w * 0.08, w * 0.6, w * 0.16), r * 0.5, r * 0.5, paint(hi, 0.55 * a))
        if style == "lit":
            c.drawRoundRect(full.makeOutset(w * 0.08, w * 0.08), r * 1.4, r * 1.4, paint(ACCENT, 0.35 * a, stroke=max(4.0, w * 0.06)))
    elif style == "ghost":
        p = paint(GHOST, 0.85 * a, stroke=max(3.0, w * 0.06)); p.setPathEffect(skia.DashPathEffect.Make([w * 0.16, w * 0.11], 0))
        c.drawRoundRect(full.makeInset(w * 0.04, w * 0.04), r, r, p)
    elif style == "hollow":
        c.drawRoundRect(full, r, r, paint(ACCENT, 0.12 * a))
        p = paint(ACCENT, 0.95 * a, stroke=max(3.0, w * 0.07)); p.setPathEffect(skia.DashPathEffect.Make([w * 0.17, w * 0.1], 0))
        c.drawRoundRect(full.makeInset(w * 0.04, w * 0.04), r, r, p)
    c.restore()


class PadGrid(Item):
    """The film's unit chart: a grid of pads, ONE PAD = $1 BILLION. Pads are not drawn until a fill reaches them.
    PadGrid(x, y, cols, pad, t_in, total, gap=None, fills=[(t, lo, hi, style, dur)], origin="top")
      x, y  = the grid's top-left (origin "top": rows fill downward; "bottom": y is the BOTTOM-left, rows pile upward)
      fills = restyle the pads from lo to hi (floats: 160 .. 191.3 -> the 192nd pad is 0.3 styled) at t, the range
              sweeping over `dur`; later fills paint over earlier ones. style: 'gold', 'lit', 'dim', 'ghost', 'hollow',
              or 'none' (removes them).
    cell_xy(i) = centre of pad i (0-based); width(), height(). A fill after t = 0 makes a tick sound (sfx)."""
    z = 30

    def __init__(self, x, y, cols, pad, t_in, total, gap=None, fills=(), origin="top", t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.cols, self.pad, self.total, self.origin = x, y, cols, pad, int(math.ceil(total)), origin
        self.gap = pad * 0.28 if gap is None else gap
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
        return self.cols * self.pad + (self.cols - 1) * self.gap

    def height(self):
        return self.rows() * self.pad + (self.rows() - 1) * self.gap

    def cell_tl(self, i):
        col, row = i % self.cols, i // self.cols
        px = self.x + col * (self.pad + self.gap)
        py = self.y + row * (self.pad + self.gap) if self.origin == "top" else self.y - self.pad - row * (self.pad + self.gap)
        return px, py

    def cell_xy(self, i):
        px, py = self.cell_tl(i)
        return px + self.pad / 2, py + self.pad / 2

    def check_rect(self, res):
        y0 = self.y if self.origin == "top" else self.y - self.height()
        return (self.x, y0, self.x + self.width(), y0 + self.height()), "Print Pads"

    def bounds(self, res):
        y0 = self.y if self.origin == "top" else self.y - self.height()
        return skia.Rect.MakeXYWH(self.x - 200, y0 - 200, self.width() + 400, self.height() + 400)

    def cues(self):
        out = []
        for (tf, lo, hi, style, dur) in self.fills:
            if tf > 0.05 and style != "none":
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
            pop = 1.0 + 0.16 * (1 - ease_out_cubic(ramp(t, last, 0.18)))
            c.save()
            if pop > 1.001:
                cx_, cy_ = px + self.pad / 2, py + self.pad / 2
                c.translate(cx_, cy_); c.scale(pop, pop); c.translate(-cx_, -cy_)
            for (a0, a1, st) in segs:
                if st and st != "none":
                    draw_pad(c, px, py, self.pad, st, a, a0, a1)
            c.restore()


# ====================================================================== parts on a zone

class PartChip(Item):
    """An IC on a zone standing for one party (YOU, YOUR BANK, NETWORK, STORE, STORE'S BANK): a dark package with tin
    pins; its name etched in white on top, a sub-label in silkscreen under it. Until lit_t it is unlit (the name
    GHOST, the pin-1 LED dark: the zone is laid out on arrival); at lit_t the name lights, the LED glows blue, a pop.
    PartChip(x, y, w, h, t_in, name, sub=None, lit_t=None, pins="lr", name_size=None, sub_size=84, glow=True)
    pin(side, f=0.5) -> (x, y) at the pin tips on side 'l' / 'r' / 't' / 'b', f along the side (for Wire)."""
    z = 40

    def __init__(self, x, y, w, h, t_in, name, sub=None, lit_t=None, pins="lr", name_size=None, sub_size=84, glow=True,
                 sub_gap=120, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.name, self.sub, self.lit_t, self.pins = x, y, w, h, name, sub, lit_t, pins
        self.name_size, self.sub_size, self.glow, self.sub_gap = name_size, sub_size, glow, sub_gap
        self.pl = 70.0                                       # pin length

    def pin(self, side, f=0.5):
        if side == "l":
            return self.x - self.w / 2 - self.pl, self.y - self.h / 2 + self.h * f
        if side == "r":
            return self.x + self.w / 2 + self.pl, self.y - self.h / 2 + self.h * f
        if side == "t":
            return self.x - self.w / 2 + self.w * f, self.y - self.h / 2 - self.pl
        return self.x - self.w / 2 + self.w * f, self.y + self.h / 2 + self.pl

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h - 300, self.w * 2, self.h * 2 + 600)

    def _nsz(self, res):
        return self.name_size or min(120, kit.fit(res, self.name, self.w * 0.8, "cond", 0.05), self.h * 0.5)

    def texts_for_check(self, res):
        out = [("CHIP " + self.name, self._nsz(res), "cond", (self.x, self.y))]
        if self.sub:
            out.append(("CHIP-SUB " + self.sub, self.sub_size, "cond", (self.x, self.y + self.h / 2)))
        return out

    def check_rect(self, res):
        b = self.y + self.h / 2 + (self.sub_gap + self.sub_size * 0.74 if self.sub else 0)
        sw = text_width(res, self.sub, self.sub_size, "cond", 0.07) / 2 if self.sub else 0
        hw = max(self.w / 2 + self.pl, sw)
        return (self.x - hw, self.y - self.h / 2, self.x + hw, b), "Sign Chip " + self.name

    def cues(self):
        return [("pop", self.lit_t, 0.45, {})] if (self.sfx and self.lit_t is not None and self.lit_t > 0.05) else []

    def draw(self, c, res, t):
        s_, a, lift = drop_anim(t, self.t_in, 0.4)
        a *= self.fade(t)
        if a <= 0:
            return
        v = 1.0 if self.lit_t is None else ramp(t, self.lit_t, 0.3)
        pop = 1.0 + 0.06 * (1 - ease_out_cubic(ramp(t, self.lit_t, 0.25))) if (self.lit_t is not None and t >= self.lit_t) else 1.0
        c.save(); c.translate(self.x, self.y); c.scale(s_ * pop, s_ * pop)
        w, h = self.w, self.h
        R = skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h)
        pp = paint(TIN, a * (0.6 + 0.4 * v))
        n_lr = max(2, int(h / 70)); n_tb = max(2, int(w / 70))
        if "l" in self.pins or "r" in self.pins:
            for i in range(n_lr):
                py = -h / 2 + (i + 0.5) * h / n_lr
                if "l" in self.pins:
                    c.drawRect(skia.Rect.MakeXYWH(-w / 2 - self.pl, py - 14, self.pl, 28), pp)
                if "r" in self.pins:
                    c.drawRect(skia.Rect.MakeXYWH(w / 2, py - 14, self.pl, 28), pp)
        if "t" in self.pins or "b" in self.pins:
            for i in range(n_tb):
                px = -w / 2 + (i + 0.5) * w / n_tb
                if "t" in self.pins:
                    c.drawRect(skia.Rect.MakeXYWH(px - 14, -h / 2 - self.pl, 28, self.pl), pp)
                if "b" in self.pins:
                    c.drawRect(skia.Rect.MakeXYWH(px - 14, h / 2, 28, self.pl), pp)
        c.drawRoundRect(R.makeOffset(16, 26), 22, 22, paint((0, 0, 0), 0.45 * a, blur=30))
        c.drawRoundRect(R, 22, 22, paint(CHIP, a))
        g = skia.GradientShader.MakeLinear([skia.Point(-w / 2, -h / 2), skia.Point(w / 2, h / 2)],
                                           [color(CHIP_HI, 0.6 * a), color(CHIP, 0.0), color((0, 0, 0), 0.3 * a)], [0.0, 0.5, 1.0])
        lp = skia.Paint(); lp.setShader(g); c.drawRoundRect(R, 22, 22, lp)
        c.drawRoundRect(R.makeInset(14, 14), 14, 14, paint(CHIP_HI, 0.4 * a, stroke=5))
        rgb = tuple(int(GHOST[i] + (INK[i] - GHOST[i]) * v) for i in range(3))
        nsz = self._nsz(res)
        draw_text(c, res, self.name, 0, nsz * 0.36, nsz, "cond", rgb, a, 0.05, "center")
        lx, ly, lr = -w / 2 + 44, -h / 2 + 44, 20
        c.drawCircle(lx, ly, lr, paint((40, 54, 62), a))
        if v > 0 and self.glow:
            _glow(c, lx, ly, lr, a * v)
        c.restore()
        if self.sub:
            srgb = tuple(int(GHOST[i] + (MUTE[i] - GHOST[i]) * v) for i in range(3))
            draw_text(c, res, self.sub, self.x, self.y + self.h / 2 + self.sub_gap + self.sub_size * 0.7, self.sub_size, "cond",
                      srgb, a, 0.07, "center")


class Wire(Item):
    """A trace drawn on along points (PCB style: give it 45-degree bends), copper on the zone; from `lit` on it
    glows signal blue; pulses=[(t0, dur)] send a glowing bead along it (money or a message moving).
    Wire(pts, t_in, dur=0.6, width=26, lit=None, pulses=(), rgb=BUS, head=None, gold=0)  head=size: an arrowhead at the
    end; gold=n: each pulse is n small gold pads (money) instead of a blue bead (a message); line=False: beads only."""
    z = 35

    def __init__(self, pts, t_in, dur=0.6, width=26, lit=None, pulses=(), rgb=BUS, head=None, bead=None, gold=0, line=True,
                 t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.gold, self.line = gold, line
        self.pts, self.dur, self.wd, self.lit, self.pulses, self.rgb, self.head = pts, dur, width, lit, list(pulses), rgb, head
        self.bead = bead or width * 2.6
        self.cum = _poly_len(pts)

    def bounds(self, res):
        xs = [p[0] for p in self.pts]; ys = [p[1] for p in self.pts]
        return skia.Rect.MakeLTRB(min(xs) - 400, min(ys) - 400, max(xs) + 400, max(ys) + 400)

    def cues(self):
        out = [("slide", t0, 0.3, {}) for (t0, d) in self.pulses if t0 > 0.05]
        return out if self.sfx else []

    def point(self, f):
        return _poly_point(self.pts, self.cum, f * self.cum[-1])

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)); a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        L_ = self.cum[-1]
        path = _poly_path(self.pts, 0, L_ * u, self.cum)
        v = 0.0 if self.lit is None else ramp(t, self.lit, 0.35)
        if self.line:
            p = paint(self.rgb, a, stroke=self.wd); p.setStrokeJoin(skia.Paint.kRound_Join); p.setStrokeCap(skia.Paint.kRound_Cap)
            c.drawPath(path, p)
        if v > 0 and self.line:
            g = paint(ACCENT, 0.3 * a * v, stroke=self.wd * 5, blur=self.wd * 1.6); g.setStrokeJoin(skia.Paint.kRound_Join)
            c.drawPath(path, g)
            q = paint(ACCENT, a * v, stroke=self.wd); q.setStrokeJoin(skia.Paint.kRound_Join); q.setStrokeCap(skia.Paint.kRound_Cap)
            c.drawPath(path, q)
        if self.head and u > 0.9:
            (x0, y0), (x1, y1) = self.pts[-2], self.pts[-1]
            _arrowhead(c, x1, y1, math.atan2(y1 - y0, x1 - x0), self.head, ACCENT if v > 0.5 else self.rgb, a)
        for (t0, d) in self.pulses:
            w_ = ramp(t, t0, d)
            if 0 < w_ < 1:
                fade_ = min(1.0, w_ * 6, (1 - w_) * 6)
                if self.gold:
                    for j in range(self.gold):
                        bx, by = self.point(clamp(ease_in_out(w_) - j * 0.06))
                        bw = self.bead * 0.9
                        draw_pad(c, bx - bw / 2, by - bw / 2, bw, "gold", a * fade_)
                else:
                    bx, by = self.point(ease_in_out(w_))
                    _glow(c, bx, by, self.bead * 0.45, a * fade_)


class LED(Item):
    """An SMD status LED: a pale package with a lens, dark until t_on, then glowing signal blue (+ an optional label
    beside it, lit with it). LED(x, y, t_on, size=80, t_in=None, label=None, label_size=110, side="r")"""
    z = 45

    def __init__(self, x, y, t_on, size=80, t_in=None, label=None, label_size=110, side="r", label_rgb=None, t_out=None,
                 z=None, sfx=True):
        super().__init__(t_on if t_in is None else t_in, t_out, z, sfx)
        self.x, self.y, self.t_on, self.size, self.label, self.label_size, self.side = x, y, t_on, size, label, label_size, side
        self.label_rgb = label_rgb or ACCENT

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 2500, self.y - 800, 5000, 1600)

    def cues(self):
        return [("pop", self.t_on, 0.4, {})] if (self.sfx and self.t_on > 0.05) else []

    def texts_for_check(self, res):
        return [("LED " + self.label, self.label_size, "cond", (self.x, self.y))] if self.label else []

    def draw(self, c, res, t):
        a = self.fade(t) * min(1.0, ramp(t, self.t_in, 0.2) * 1.5)
        if a <= 0:
            return
        s = self.size
        c.drawRoundRect(skia.Rect.MakeXYWH(self.x - s * 1.25, self.y - s * 0.8, s * 2.5, s * 1.6), s * 0.2, s * 0.2,
                        paint((206, 212, 204), 0.95 * a))
        c.drawRect(skia.Rect.MakeXYWH(self.x - s * 1.25, self.y - s * 0.8, s * 0.3, s * 1.6), paint(TIN, a))
        c.drawRect(skia.Rect.MakeXYWH(self.x + s * 0.95, self.y - s * 0.8, s * 0.3, s * 1.6), paint(TIN, a))
        c.drawCircle(self.x, self.y, s * 0.55, paint((70, 92, 104), a))
        v = ramp(t, self.t_on, 0.15)
        if v > 0:
            _glow(c, self.x, self.y, s * 0.55, a * v)
        if self.label:
            la = a * (0.25 + 0.75 * v)
            if self.side == "r":
                draw_text(c, res, self.label, self.x + s * 1.9, self.y + self.label_size * 0.36, self.label_size, "cond",
                          self.label_rgb, la, 0.06, "left")
            else:
                draw_text(c, res, self.label, self.x - s * 1.9, self.y + self.label_size * 0.36, self.label_size, "cond",
                          self.label_rgb, la, 0.06, "right")


# ====================================================================== drawings: card, statement, money bar, tick

class PayCard(Item):
    """A generic payment card (no brand, no real design, no number): a rounded body, an EMV chip, the contactless
    mark and rows of dots. tier: 'plain' (slate), 'rewards' (blue), 'premium' (black), 'top' (graphite, a fine
    line pattern). PayCard(x, y, w, t_in, rot=0, tier='plain', drop=True)"""
    z = 42

    def __init__(self, x, y, w, t_in, rot=0.0, tier="plain", drop=True, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.rot, self.tier, self.drop = x, y, w, rot, tier, drop
        self.h = w / 1.586

    def check_rect(self, res):
        th = math.radians(self.rot); c_, s_ = abs(math.cos(th)), abs(math.sin(th))
        W_, H_ = self.w * c_ + self.h * s_, self.w * s_ + self.h * c_
        return (self.x - W_ / 2, self.y - H_ / 2, self.x + W_ / 2, self.y + H_ / 2), "Print Card"

    def chip_xy(self):
        th = math.radians(self.rot)
        dx, dy = -self.w * 0.30, -self.h * 0.02
        return self.x + dx * math.cos(th) - dy * math.sin(th), self.y + dx * math.sin(th) + dy * math.cos(th)

    def bounds(self, res):
        R = self.w * 0.8 + 300
        return skia.Rect.MakeXYWH(self.x - R, self.y - R, 2 * R, 2 * R)

    def cues(self):
        return [("slide", self.t_in, 0.4, {})] if (self.sfx and self.t_in > 0.05) else []

    def draw(self, c, res, t):
        if self.drop:
            s, a, lift = drop_anim(t, self.t_in, 0.45)
        else:
            s, a, lift = 1.0, min(1.0, ramp(t, self.t_in, 0.2) * 1.5), 0.0
        a *= self.fade(t)
        if a <= 0:
            return
        w, h = self.w, self.h
        body, edge = {"plain": ((52, 64, 78), (90, 104, 120)), "rewards": ((24, 70, 128), (70, 126, 190)),
                      "premium": ((20, 21, 24), (70, 72, 78)), "top": ((92, 96, 102), (170, 176, 182))}[self.tier]
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot + 2.0 * lift); c.scale(s, s)
        R = skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h)
        rad = w * 0.055
        c.drawRoundRect(R.makeOffset(w * 0.015, w * 0.03 + 40 * lift), rad, rad, paint((0, 0, 0), 0.5 * a, blur=w * 0.03 + 50 * lift))
        c.drawRoundRect(R, rad, rad, paint(body, a))
        g = skia.GradientShader.MakeLinear([skia.Point(-w / 2, -h / 2), skia.Point(w / 2, h / 2)],
                                           [color(edge, 0.55 * a), color(body, 0.0), color((0, 0, 0), 0.35 * a)], [0.0, 0.55, 1.0])
        lp = skia.Paint(); lp.setShader(g); c.drawRoundRect(R, rad, rad, lp)
        if self.tier == "top":
            c.save(); c.clipRRect(skia.RRect.MakeRectXY(R, rad, rad), skia.ClipOp.kIntersect, True)
            lpn = paint((210, 214, 220), 0.12 * a, stroke=3)
            yy = -h / 2
            while yy < h / 2:
                c.drawLine(-w / 2, yy, w / 2, yy, lpn); yy += w * 0.012
            c.restore()
        c.drawRoundRect(R, rad, rad, paint(edge, 0.6 * a, stroke=max(4.0, w * 0.006)))
        # the EMV chip
        cw, ch = w * 0.15, w * 0.115
        cx_, cy_ = -w * 0.30, -h * 0.02
        CR = skia.Rect.MakeXYWH(cx_ - cw / 2, cy_ - ch / 2, cw, ch)
        c.drawRoundRect(CR, cw * 0.16, cw * 0.16, paint(GOLD, a))
        c.drawRoundRect(skia.Rect.MakeXYWH(cx_ - cw / 2, cy_ - ch / 2, cw, ch * 0.35), cw * 0.16, cw * 0.16, paint(GOLD_HI, 0.4 * a))
        lp2 = paint(GOLD_DK, a, stroke=max(2.0, w * 0.004))
        c.drawLine(cx_ - cw / 2, cy_, cx_ + cw / 2, cy_, lp2)
        c.drawLine(cx_, cy_ - ch / 2, cx_, cy_ + ch / 2, lp2)
        c.drawLine(cx_ - cw / 2, cy_ - ch * 0.25, cx_ - cw * 0.2, cy_ - ch * 0.25, lp2)
        c.drawLine(cx_ + cw * 0.2, cy_ + ch * 0.25, cx_ + cw / 2, cy_ + ch * 0.25, lp2)
        c.drawRoundRect(CR, cw * 0.16, cw * 0.16, paint(GOLD_DK, a, stroke=max(2.0, w * 0.004)))
        # the contactless mark: four arcs
        ax, ay = -w * 0.13, -h * 0.02
        for i in range(4):
            rr_ = w * (0.022 + 0.022 * i)
            ap = paint((236, 240, 236), 0.75 * a, stroke=max(3.0, w * 0.008)); ap.setStrokeCap(skia.Paint.kRound_Cap)
            c.drawArc(skia.Rect.MakeXYWH(ax - rr_, ay - rr_, 2 * rr_, 2 * rr_), -40, 80, False, ap)
        # rows of dots (no number)
        dp = paint((226, 230, 228), 0.7 * a)
        for gidx in range(4):
            for d in range(4):
                c.drawCircle(-w * 0.40 + gidx * w * 0.21 + d * w * 0.038, h * 0.27, w * 0.011, dp)
        c.drawRoundRect(skia.Rect.MakeXYWH(-w * 0.40, h * 0.36, w * 0.3, h * 0.035), 6, 6, paint((226, 230, 228), 0.35 * a))
        c.restore()


class Slip(Item):
    """A paper slip lying on the board: a statement (an ILLUSTRATION, not a real document). A header, grey rows, then
    labelled lines that appear on their cues; an optional stamp pressed on at its time.
    Slip(x, y, w, h, t_in, title="STATEMENT", rows=[(label, value, t, rgb)], stamp=(text, t), rot=0, size=100,
         stamp_at=(fx, fy))  stamp_at = the stamp's centre as fractions of w, h from the slip's centre"""
    z = 38

    def __init__(self, x, y, w, h, t_in, title="STATEMENT", rows=(), stamp=None, rot=0.0, size=100, grey_rows=2, note=None,
                 stamp_at=(0.12, 0.05), t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.stamp_at = stamp_at
        self.x, self.y, self.w, self.h, self.title, self.rows, self.stamp, self.rot, self.size = x, y, w, h, title, rows, stamp, rot, size
        self.grey_rows, self.note = grey_rows, note

    def bounds(self, res):
        R = max(self.w, self.h) * 0.8 + 300
        return skia.Rect.MakeXYWH(self.x - R, self.y - R, 2 * R, 2 * R)

    def texts_for_check(self, res):
        out = [("SLIP " + self.title, self.size * 1.05, "cond", (self.x, self.y))]
        out += [("SLIP-ROW " + lab, self.size, "cond", (self.x, self.y)) for lab, _, _, _ in self.rows]
        if self.note:
            out.append(("SLIP-NOTE " + self.note, self.size * 0.62, "cond", (self.x, self.y)))
        return out

    def check_rect(self, res):
        th = math.radians(self.rot); c_, s_ = abs(math.cos(th)), abs(math.sin(th))
        W_, H_ = self.w * c_ + self.h * s_, self.w * s_ + self.h * c_
        return (self.x - W_ / 2, self.y - H_ / 2, self.x + W_ / 2, self.y + H_ / 2), "Sign Slip"

    def cues(self):
        out = [("pop", self.t_in, 0.5, {})] if self.t_in > 0.05 else []
        if self.stamp:
            out.append(("stamp", self.stamp[1], 0.6, {}))
        return out if self.sfx else []

    def shakes(self):
        return [(self.stamp[1] + 0.03, 6, 0.2)] if self.stamp else []

    def draw(self, c, res, t):
        s, a, lift = drop_anim(t, self.t_in)
        a *= self.fade(t)
        if a <= 0:
            return
        W, H, sz = self.w, self.h, self.size
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot + 2.0 * lift); c.scale(s, s)
        c.drawRect(skia.Rect.MakeXYWH(-W / 2 + 14, -H / 2 + 22 + 50 * lift, W, H), paint((0, 0, 0), 0.45 * a, blur=30 + 40 * lift))
        c.drawRect(skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H), paint(PAPER, a))
        paper_fill(c, res, skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H), 0.15 * a, 1.0)
        pad = W * 0.08
        lx, rx = -W / 2 + pad, W / 2 - pad
        y = -H / 2 + pad + sz * 0.9
        draw_text(c, res, self.title, lx, y, sz * 1.05, "cond", PAPER_INK, a, 0.08, "left")
        y += sz * 0.45
        c.drawLine(lx, y, rx, y, paint(PAPER_MUTE, 0.6 * a, stroke=5))
        rp = paint((200, 198, 190), 0.9 * a, stroke=sz * 0.26); rp.setStrokeCap(skia.Paint.kRound_Cap)
        for k in range(self.grey_rows):
            y += sz * 0.95
            c.drawLine(lx, y - sz * 0.25, lx + (rx - lx) * (0.55 + 0.25 * _hash(k + 3)), y - sz * 0.25, rp)
        for (label, value, tr, rgb) in self.rows:
            y += sz * 1.25
            v = ramp(t, tr, 0.25)
            if v <= 0:
                continue
            draw_text(c, res, label, lx, y, sz, "cond", PAPER_MUTE, a * v, 0.06, "left")
            draw_text(c, res, value, rx, y, sz * 1.1, "cond", rgb or PAPER_INK, a * v, 0.04, "right")
        if self.note:
            draw_text(c, res, self.note, lx, H / 2 - pad * 0.7, sz * 0.62, "cond", PAPER_MUTE, a, 0.08, "left")
        if self.stamp:
            text, ts = self.stamp[0], self.stamp[1]
            u = ramp(t, ts, 0.12)
            if u > 0:
                sc = 1.35 - 0.35 * ease_out_cubic(u)
                c.save(); c.translate(W * self.stamp_at[0], H * self.stamp_at[1]); c.rotate(-8); c.scale(sc, sc)
                ssz = sz * 1.15
                tw = text_width(res, text, ssz, "cond", 0.08)
                box = skia.Rect.MakeXYWH(-tw / 2 - ssz * 0.35, -ssz * 0.85, tw + ssz * 0.7, ssz * 1.25)
                c.drawRoundRect(box, 16, 16, paint(ACCENT_DEEP, 0.85 * a * u, stroke=ssz * 0.09))
                draw_text(c, res, text, 0, ssz * 0.18, ssz, "cond", ACCENT_DEEP, 0.85 * a * u, 0.08, "center")
                c.restore()
        c.restore()


class MoneyBar(Item):
    """An amount as one gold bar (a wide pad): it slides in, and cuts=[(t, frac)] nick pieces off its right end (each
    frac is a share of the whole bar): the piece turns signal blue, drops a little and leaves a hollow outline.
    MoneyBar(x, y, w, h, t_in, label="$100", cuts=[(t, frac)], dur=0.5)  (x, y = left, centre line)
    cut_x(k) = the centre x of cut k (for its label)."""
    z = 36

    def __init__(self, x, y, w, h, t_in, label="", cuts=(), dur=0.5, label_size=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.label, self.cuts, self.dur = x, y, w, h, label, list(cuts), dur
        self.label_size = label_size or h * 0.62

    def cut_x(self, k):
        right = self.x + self.w * (1 - sum(f for _, f in self.cuts[:k]))
        return right - self.w * self.cuts[k][1] / 2

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 300, self.y - self.h - 400, self.w + 600, self.h * 2 + 800)

    def cues(self):
        out = [("slide", self.t_in, 0.4, {})] if self.t_in > 0.05 else []
        out += [("snip", tc, 0.45, {}) for tc, _ in self.cuts if tc > 0.05]
        return out if self.sfx else []

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)); a = self.fade(t) * min(1.0, u * 3)
        if a <= 0:
            return
        h, r = self.h, self.h * 0.18
        right = self.x + self.w * u
        for (tc, f) in self.cuts:
            if t >= tc:
                right -= self.w * f
        top = self.y - h / 2
        body = skia.Rect.MakeLTRB(self.x, top, max(self.x + 1, right), top + h)
        c.drawRoundRect(body.makeOffset(10, 18), r, r, paint((0, 0, 0), 0.4 * a, blur=26))
        c.drawRoundRect(body, r, r, paint(GOLD_DK, a))
        c.drawRoundRect(skia.Rect.MakeLTRB(body.left(), body.top(), body.right() - h * 0.05, body.bottom() - h * 0.06), r, r, paint(GOLD, a))
        c.drawRoundRect(skia.Rect.MakeLTRB(body.left() + h * 0.12, body.top() + h * 0.1, body.left() + (body.width()) * 0.7,
                                           body.top() + h * 0.24), r * 0.5, r * 0.5, paint(GOLD_HI, 0.5 * a))
        if self.label:
            draw_text(c, res, self.label, self.x + h * 0.3, self.y + self.label_size * 0.36, self.label_size, "cond", (40, 30, 10),
                      a, 0.04, "left")
        # the cut pieces: blue, dropping a little, then a hollow outline where they were
        edge = self.x + self.w
        for (tc, f) in self.cuts:
            pw = self.w * f
            x1 = edge; x0 = edge - pw; edge = x0
            v = ramp(t, tc, 0.5)
            if v <= 0:
                continue
            hp = paint(ACCENT, 0.9 * a, stroke=max(4.0, h * 0.05)); hp.setPathEffect(skia.DashPathEffect.Make([h * 0.14, h * 0.09], 0))
            c.drawRoundRect(skia.Rect.MakeLTRB(x0 + 4, top + 4, x1 - 4, top + h - 4), r, r, hp)
            dy = h * 0.9 * ease_out_cubic(v)
            pa = a * (1 - 0.35 * v)
            c.drawRoundRect(skia.Rect.MakeLTRB(x0 + 6, top + dy, x1 - 6, top + h + dy), r, r, paint(ACCENT_FILL, pa))


class Check(Item):
    """A drawn tick mark (Bebas Neue has no check glyph). Check(x, y, size, t_in, rgb=ACCENT, width=None, dur=0.25)"""
    z = 50

    def __init__(self, x, y, size, t_in, rgb=ACCENT, width=None, dur=0.25, t_out=None, z=None, sfx=False):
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
    """A signal sent from a point (a tap, an approval): a blue glow and two rings expanding from it.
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
        g = 1 - ramp(t, self.t_in + 0.2, 0.9)
        if g > 0 and t >= self.t_in:
            _glow(c, self.x, self.y, self.r * 0.22, g)


# ====================================================================== copied from L024 (via L023)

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


def _arrowhead(c, x, y, ang, h, rgb, a):
    hp = skia.Path()
    hp.moveTo(x + math.cos(ang) * h * 0.55, y + math.sin(ang) * h * 0.55)
    hp.lineTo(x + math.cos(ang + 2.5) * h, y + math.sin(ang + 2.5) * h)
    hp.lineTo(x + math.cos(ang - 2.5) * h, y + math.sin(ang - 2.5) * h)
    hp.close()
    c.drawPath(hp, paint(rgb, a))


class LitTxt(kit.Txt):
    """kit Txt drawn in `dim_rgb` from t_in (an unlit print: a station laid out on arrival, never half-empty) until
    lit_t, then lit to rgb over 0.3 s. LitTxt(text, x, y, size, t_in, lit_t, rgb=INK, dim_rgb=GHOST, **Txt_kwargs)"""

    def __init__(self, text, x, y, size, t_in, lit_t, rgb=INK, dim_rgb=GHOST, **k):
        super().__init__(text, x, y, size, t_in, rgb=rgb, **k)
        self.lit_t, self.lit_rgb, self.dim_rgb = lit_t, rgb, dim_rgb

    def draw(self, c, res, t):
        v = ramp(t, self.lit_t, 0.3)
        self.rgb = tuple(int(self.dim_rgb[i] + (self.lit_rgb[i] - self.dim_rgb[i]) * v) for i in range(3))
        super().draw(c, res, t)


class Ring(Item):
    """A plain circle (stroke) drawn on clockwise from 12 o'clock over dur: a target's rings, a mark round a figure.
    Ring(x, y, r, t_in, width=10, rgb=INK, dur=0.01, dash=None)"""
    z = 20

    def __init__(self, x, y, r, t_in, width=10, rgb=INK, dur=0.01, dash=None, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.wd, self.rgb, self.dur, self.dash = x, y, r, width, rgb, dur, dash

    def bounds(self, res):
        R = self.r + self.wd + 100
        return skia.Rect.MakeLTRB(self.x - R, self.y - R, self.x + R, self.y + R)

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)); a = self.fade(t) * min(1.0, ramp(t, self.t_in, 0.15) * 1.5)
        if u <= 0 or a <= 0:
            return
        p = paint(self.rgb, a, stroke=self.wd)
        if self.dash:
            p.setPathEffect(skia.DashPathEffect.Make(list(self.dash), 0))
        R = skia.Rect.MakeLTRB(self.x - self.r, self.y - self.r, self.x + self.r, self.y + self.r)
        if u >= 0.999:
            c.drawOval(R, p)
        else:
            c.drawArc(R, -90, 360 * u, False, p)




# ====================================================================== stage 2 (chapters II and III)

class FeeMeter(Item):
    """ch2 C: a fee meter, an LED bar-graph part standing upright: a dark housing with silkscreen ticks; a gold column
    (money) rises in it from t_fill to value / vmax of its height, segmented every `seg` (a bar-graph LED). One scale for
    every meter (same h, vmax). top_y() = the column's top at its value (the figure rides on it).
    FeeMeter(x, yb, w, h, t_in, value, vmax, t_fill, dur=0.5, seg=0.10, ticks=(...), lit_t=None)   (yb = bottom)"""
    z = 34

    def __init__(self, x, yb, w, h, t_in, value, vmax, t_fill, dur=0.5, seg=0.10, ticks=(0.5, 1.0, 1.5, 2.0, 2.5), lit_t=None,
                 t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.yb, self.w, self.h, self.value, self.vmax = x, yb, w, h, value, vmax
        self.t_fill, self.dur, self.seg, self.ticks, self.lit_t = t_fill, dur, seg, ticks, lit_t
        self.pad = 26.0

    def _y(self, v):
        return self.yb - self.pad - (self.h - 2 * self.pad) * v / self.vmax

    def top_y(self):
        return self._y(self.value)

    def check_rect(self, res):
        return (self.x - self.w / 2 - 40, self.yb - self.h - 40, self.x + self.w / 2 + 90, self.yb + 40), "Sign Meter"

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w - 200, self.yb - self.h - 300, self.w * 2 + 400, self.h + 600)

    def cues(self):
        return [("ticks", self.t_fill, 0.45, {})] if (self.sfx and self.t_fill > 0.05) else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.25)
        if a <= 0:
            return
        x0, x1, y0, y1 = self.x - self.w / 2, self.x + self.w / 2, self.yb - self.h, self.yb
        R = skia.Rect.MakeLTRB(x0, y0, x1, y1)
        c.drawRoundRect(R.makeOffset(12, 20), 18, 18, paint((0, 0, 0), 0.45 * a, blur=26))
        c.drawRoundRect(R, 18, 18, paint(CHIP, a))
        c.drawRoundRect(R.makeInset(10, 10), 12, 12, paint(CHIP_HI, 0.45 * a, stroke=5))
        lit = ramp(t, self.lit_t, 0.3) if self.lit_t is not None else 0.0
        c.drawRoundRect(R.makeOutset(34, 34), 26, 26, paint(SILK, 0.5 * a, stroke=8))
        if lit > 0:
            c.drawRoundRect(R.makeOutset(34, 34), 26, 26, paint(ACCENT, 0.9 * a * lit, stroke=10))
        for v in self.ticks:                                    # silkscreen ticks on the right (one scale)
            yy = self._y(v)
            c.drawLine(x1 + 34, yy, x1 + 84, yy, paint(SILK, 0.6 * a, stroke=7))
        u = ease_out_cubic(ramp(t, self.t_fill, self.dur))
        level = self.value * u
        n = int(math.ceil(self.vmax / self.seg - 1e-9))
        ix0, ix1 = x0 + self.pad, x1 - self.pad
        for k in range(n):
            lo, hi = k * self.seg, min(self.vmax, (k + 1) * self.seg)
            ya, yb_ = self._y(hi) + 3, self._y(lo) - 3
            c.drawRect(skia.Rect.MakeLTRB(ix0, ya, ix1, yb_), paint((40, 46, 50), a))
            if level > lo:
                f = min(1.0, (level - lo) / (hi - lo))
                yt = yb_ - (yb_ - ya) * f
                c.drawRect(skia.Rect.MakeLTRB(ix0, yt, ix1, yb_), paint(GOLD, a))
                c.drawRect(skia.Rect.MakeLTRB(ix0, yt, ix0 + (ix1 - ix0) * 0.22, yb_), paint(GOLD_HI, 0.45 * a))
        if u > 0 and level > 0:                                  # the column's glow while it rises
            g = 1 - ramp(t, self.t_fill + self.dur, 0.5)
            if g > 0:
                c.drawRect(skia.Rect.MakeLTRB(ix0 - 10, self._y(level) - 10, ix1 + 10, self.yb - self.pad + 10),
                           paint(GOLD_HI, 0.25 * a * g, blur=30))


class Footprint(Item):
    """An IC footprint with no part fitted: bare gold pads where a PartChip's pins would sit (pins 'lr'), the body's
    courtyard as a dashed outline, a silkscreen frame with a pin-1 dot. ch3 D: what the network does NOT have (loans,
    credit losses) and what your bank does (a PartChip of the same x, y, w, h drops onto it on its word).
    Footprint(x, y, w, h, t_in, lit_t=None)  lit_t: the frame turns signal blue (a mark on its word)."""
    z = 30

    def __init__(self, x, y, w, h, t_in, lit_t=None, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.lit_t = x, y, w, h, lit_t

    def check_rect(self, res):
        return (self.x - self.w / 2 - 140, self.y - self.h / 2 - 60, self.x + self.w / 2 + 140, self.y + self.h / 2 + 60), \
            "Sign Footprint"

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.25)
        if a <= 0:
            return
        x, y, w, h = self.x, self.y, self.w, self.h
        n = max(2, int(h / 70))
        for i in range(n):
            py = y - h / 2 + (i + 0.5) * h / n
            for (px0, px1) in ((x - w / 2 - 88, x - w / 2 + 20), (x + w / 2 - 20, x + w / 2 + 88)):
                r_ = skia.Rect.MakeLTRB(px0, py - 22, px1, py + 22)
                c.drawRoundRect(r_, 8, 8, paint(GOLD, 0.9 * a))
                c.drawRoundRect(skia.Rect.MakeLTRB(px0, py - 22, px1, py - 10), 6, 6, paint(GOLD_HI, 0.4 * a))
        dp = paint(GHOST, 0.9 * a, stroke=8); dp.setPathEffect(skia.DashPathEffect.Make([30, 22], 0))
        c.drawRoundRect(skia.Rect.MakeXYWH(x - w / 2 + 40, y - h / 2 + 10, w - 80, h - 20), 16, 16, dp)
        fr = skia.Rect.MakeLTRB(x - w / 2 - 130, y - h / 2 - 50, x + w / 2 + 130, y + h / 2 + 50)
        lit = ramp(t, self.lit_t, 0.3) if self.lit_t is not None else 0.0
        rgb = tuple(int(SILK[i] + (ACCENT[i] - SILK[i]) * lit) for i in range(3))
        c.drawRect(fr, paint(rgb, (0.55 + 0.4 * lit) * a, stroke=8 + 4 * lit))
        c.drawCircle(fr.left() - 40, fr.top() + 10, 16, paint(rgb, (0.7 + 0.3 * lit) * a))


class Loupe(Item):
    """ch3 B: a magnifier over the right end of a bar: a small ring at the bar's end (sx, sy, r0), two leader lines and a
    big lens (x, y, R) that shows the bar's end magnified (its last `span` of the bar's length across 1.5 R): gold body,
    the last `frac` of the bar lit SIGNAL BLUE from t_lit, then bare board. A tiny share made visible (30¢ of $100).
    Loupe(sx, sy, r0, x, y, R, t_in, frac, t_lit, span=0.01, bar_h=0.62)"""
    z = 52

    def __init__(self, sx, sy, r0, x, y, R, t_in, frac, t_lit, span=0.01, bar_h=0.62, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.sx, self.sy, self.r0, self.x, self.y, self.R = sx, sy, r0, x, y, R
        self.frac, self.t_lit, self.span, self.bar_h = frac, t_lit, span, bar_h

    def sliver_x(self):
        """centre x of the lit share inside the lens"""
        xe = self.x + self.R * 0.42
        return xe - self.frac * (1.5 * self.R / self.span) / 2

    def check_rect(self, res):
        return (self.x - self.R - 20, self.y - self.R - 20, self.x + self.R + 20, self.y + self.R + 20), "Sign Loupe"

    def bounds(self, res):
        l = min(self.sx - self.r0, self.x - self.R) - 200; r = max(self.sx + self.r0, self.x + self.R) + 200
        tp = min(self.sy - self.r0, self.y - self.R) - 200; b = max(self.sy + self.r0, self.y + self.R) + 200
        return skia.Rect.MakeLTRB(l, tp, r, b)

    def cues(self):
        out = [("pop", self.t_in, 0.5, {})] if self.t_in > 0.05 else []
        out += [("pop", self.t_lit, 0.4, {})] if self.t_lit > 0.05 else []
        return out if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.2)
        if a <= 0:
            return
        g = ease_out_back(ramp(t, self.t_in, 0.45), 1.2)
        R = self.R * max(0.02, g)
        # the small ring on the bar, the leader lines (outer tangents)
        rp = paint(SILK, 0.85 * a, stroke=10)
        c.drawCircle(self.sx, self.sy, self.r0, rp)
        dx, dy = self.x - self.sx, self.y - self.sy
        d = math.hypot(dx, dy) or 1.0
        ux, uy = dx / d, dy / d
        nx, ny = -uy, ux
        lp = paint(SILK, 0.55 * a, stroke=7)
        for s in (-1, 1):
            c.drawLine(self.sx + s * nx * self.r0, self.sy + s * ny * self.r0, self.x + s * nx * R, self.y + s * ny * R, lp)
        # the lens
        c.drawCircle(self.x + 20, self.y + 30, R, paint((0, 0, 0), 0.5 * a, blur=40))
        c.save()
        clip = skia.Path(); clip.addCircle(self.x, self.y, R)
        c.clipPath(clip, skia.ClipOp.kIntersect, True)
        c.drawCircle(self.x, self.y, R, paint(MASK_DK, a))
        k = 1.5 * R / self.span                                  # lens px per unit of the bar's length
        xe = self.x + R * 0.42
        bh = self.bar_h * R
        body = skia.Rect.MakeLTRB(self.x - R * 1.2, self.y - bh / 2, xe, self.y + bh / 2)
        rr = bh * 0.14
        c.drawRoundRect(body.makeOffset(10, 16), rr, rr, paint((0, 0, 0), 0.4 * a, blur=20))
        c.drawRoundRect(body, rr, rr, paint(GOLD_DK, a))
        c.drawRoundRect(skia.Rect.MakeLTRB(body.left(), body.top(), xe - bh * 0.04, body.bottom() - bh * 0.05), rr, rr, paint(GOLD, a))
        c.drawRoundRect(skia.Rect.MakeLTRB(body.left(), body.top() + bh * 0.1, xe - bh * 0.3, body.top() + bh * 0.22), rr * 0.5,
                        rr * 0.5, paint(GOLD_HI, 0.5 * a))
        v = ramp(t, self.t_lit, 0.3)
        if v > 0:
            xs = xe - self.frac * k
            sl = skia.Rect.MakeLTRB(xs, body.top(), xe, body.bottom())
            c.save(); c.clipRRect(skia.RRect.MakeRectXY(body, rr, rr), skia.ClipOp.kIntersect, True)
            c.drawRect(sl, paint(ACCENT_FILL, a * v))
            c.drawRect(skia.Rect.MakeLTRB(xs, body.top() + bh * 0.1, xs + (xe - xs) * 0.5, body.top() + bh * 0.22),
                       paint(ACCENT_GLOW, 0.5 * a * v))
            c.restore()
            c.drawRect(sl.makeOutset(10, 10), paint(ACCENT, 0.35 * a * v, stroke=8, blur=6))
        # glass: a soft highlight arc
        hp = paint((255, 255, 255), 0.10 * a, stroke=R * 0.10); hp.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawArc(skia.Rect.MakeXYWH(self.x - R * 0.82, self.y - R * 0.82, R * 1.64, R * 1.64), 200, 70, False, hp)
        c.restore()
        c.drawCircle(self.x, self.y, R, paint(SILK, 0.92 * a, stroke=16))
        c.drawCircle(self.x, self.y, R + 22, paint(CHIP_HI, 0.6 * a, stroke=10))


class PriceTag(Item):
    """ch2 F: a paper price tag on a string (an illustration): a small 'PRICE' and the price in dark ink; under them a
    thin bar of what the price pays for, whose right-hand `frac` (the swipe fee) lights blue at fee_t with a ring and a
    small line of type under it (`fee_label`). PriceTag(x, y, w, h, t_in, price="$100", frac=0.022, fee_t=None, rot=-3)"""
    z = 40

    def __init__(self, x, y, w, h, t_in, price="$100", frac=0.022, fee_t=None, fee_label="", rot=-3.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.price, self.frac, self.fee_t, self.rot = x, y, w, h, price, frac, fee_t, rot
        self.fee_label = fee_label

    def check_rect(self, res):
        th = math.radians(self.rot); c_, s_ = abs(math.cos(th)), abs(math.sin(th))
        W_, H_ = self.w * c_ + self.h * s_, self.w * s_ + self.h * c_
        return (self.x - W_ / 2, self.y - H_ / 2, self.x + W_ / 2, self.y + H_ / 2), "Print Tag"

    def bounds(self, res):
        R = max(self.w, self.h) * 0.9 + 400
        return skia.Rect.MakeXYWH(self.x - R, self.y - R, 2 * R, 2 * R)

    def cues(self):
        out = [("slide", self.t_in, 0.4, {})] if self.t_in > 0.05 else []
        if self.fee_t is not None and self.fee_t > 0.05:
            out.append(("pop", self.fee_t, 0.45, {}))
        return out if self.sfx else []

    def draw(self, c, res, t):
        s, a, lift = drop_anim(t, self.t_in, 0.45)
        a *= self.fade(t)
        if a <= 0:
            return
        W, H = self.w, self.h
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot + 2.0 * lift); c.scale(s, s)
        nose = H * 0.42
        p = skia.Path()
        p.moveTo(-W / 2 + nose, -H / 2); p.lineTo(W / 2, -H / 2); p.lineTo(W / 2, H / 2); p.lineTo(-W / 2 + nose, H / 2)
        p.lineTo(-W / 2, 0); p.close()
        c.save(); c.translate(14, 24 + 50 * lift); c.drawPath(p, paint((0, 0, 0), 0.45 * a, blur=30 + 40 * lift)); c.restore()
        c.drawPath(p, paint(PAPER, a))
        c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True)
        paper_fill(c, res, skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H), 0.15 * a, 1.0)
        c.restore()
        hx = -W / 2 + nose * 0.62
        c.drawCircle(hx, 0, H * 0.07, paint((60, 64, 60), 0.85 * a))
        c.drawCircle(hx, 0, H * 0.07, paint(PAPER_MUTE, a, stroke=6))
        sp = paint((214, 208, 190), 0.9 * a, stroke=10)               # the string
        st = skia.Path(); st.moveTo(hx, 0); st.cubicTo(hx - W * 0.2, -H * 0.2, hx - W * 0.25, -H * 0.55, hx - W * 0.12, -H * 0.85)
        c.drawPath(st, sp)
        lx = -W / 2 + nose + W * 0.06
        rx = W / 2 - W * 0.07
        draw_text(c, res, "PRICE", lx, -H / 2 + H * 0.24, H * 0.13, "cond", PAPER_MUTE, a, 0.12, "left")
        draw_text(c, res, self.price, lx, H * 0.16, H * 0.42, "cond", PAPER_INK, a, 0.02, "left")
        # what the price pays for: one thin bar; its last `frac` is the swipe fee
        by, bh = H * 0.27, H * 0.075
        bar = skia.Rect.MakeLTRB(lx, by, rx, by + bh)
        c.drawRoundRect(bar, bh * 0.3, bh * 0.3, paint((196, 186, 160), a))
        v = ramp(t, self.fee_t, 0.3) if self.fee_t is not None else 0.0
        if v > 0:
            xs = rx - (rx - lx) * self.frac
            c.drawRect(skia.Rect.MakeLTRB(xs, by, rx, by + bh), paint(ACCENT_DEEP, a * v))
            rr_ = max(bh * 0.9, 34)
            c.drawCircle((xs + rx) / 2, by + bh / 2, rr_ * (1.6 - 0.6 * ease_out_cubic(v)), paint(ACCENT_DEEP, 0.9 * a * v, stroke=7))
            if self.fee_label:
                draw_text(c, res, self.fee_label, rx, by + bh + H * 0.17, H * 0.145, "cond", ACCENT_DEEP, a * v, 0.05, "right")
        c.restore()


class ShareBar(Item):
    """An amount as a gold bar whose share `frac` (from the left) lights SIGNAL BLUE at t_part, growing over dur (profit
    per $1 of revenue). ShareBar(x0, y, w, h, t_in, frac, t_part, dur=0.6)  (x0 = left end, y = centre line)
    part_x() = the right end of the blue share."""
    z = 36

    def __init__(self, x0, y, w, h, t_in, frac, t_part, dur=0.6, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.y, self.w, self.h, self.frac, self.t_part, self.dur = x0, y, w, h, frac, t_part, dur

    def part_x(self):
        return self.x0 + self.w * self.frac

    def check_rect(self, res):
        return (self.x0, self.y - self.h / 2, self.x0 + self.w, self.y + self.h / 2), "Sign Bar"

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x0 - 300, self.y - self.h - 300, self.w + 600, self.h * 2 + 600)

    def cues(self):
        return [("pop", self.t_part, 0.45, {})] if (self.sfx and self.t_part > 0.05) else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.25)
        if a <= 0:
            return
        h, r = self.h, self.h * 0.16
        body = skia.Rect.MakeXYWH(self.x0, self.y - h / 2, self.w, h)
        c.drawRoundRect(body.makeOffset(10, 16), r, r, paint((0, 0, 0), 0.4 * a, blur=24))
        c.drawRoundRect(body, r, r, paint(GOLD_DK, a))
        c.drawRoundRect(skia.Rect.MakeLTRB(body.left(), body.top(), body.right() - h * 0.05, body.bottom() - h * 0.06), r, r, paint(GOLD, a))
        c.drawRoundRect(skia.Rect.MakeLTRB(body.left() + h * 0.12, body.top() + h * 0.1, body.left() + self.w * 0.75,
                                           body.top() + h * 0.22), r * 0.5, r * 0.5, paint(GOLD_HI, 0.5 * a))
        u = ease_out_cubic(ramp(t, self.t_part, self.dur))
        if u > 0:
            xr = self.x0 + max(h * 0.12, self.w * self.frac * u)
            c.save(); c.clipRRect(skia.RRect.MakeRectXY(body, r, r), skia.ClipOp.kIntersect, True)
            c.drawRect(skia.Rect.MakeLTRB(self.x0, body.top(), xr, body.bottom()), paint(ACCENT_FILL, a))
            c.drawRect(skia.Rect.MakeLTRB(self.x0, body.top() + h * 0.1, xr, body.top() + h * 0.22), paint(ACCENT_GLOW, 0.45 * a))
            c.restore()
            c.drawLine(xr, body.top() - 16, xr, body.bottom() + 16, paint(ACCENT, a, stroke=8))


class Shine(Item):
    """A bright band of light that sweeps once across a rect (left -> right) over dur, clipped to it (screen blend):
    money flowing through a bar. Shine(x0, y0, x1, y1, t_in, dur=0.8, radius=30, passes=1)"""
    z = 37

    def __init__(self, x0, y0, x1, y1, t_in, dur=0.8, radius=30, passes=1, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.r, self.dur, self.radius, self.passes = (x0, y0, x1, y1), dur, radius, passes

    def bounds(self, res):
        x0, y0, x1, y1 = self.r
        return skia.Rect.MakeLTRB(x0 - 200, y0 - 200, x1 + 200, y1 + 200)

    def draw(self, c, res, t):
        x0, y0, x1, y1 = self.r
        a = self.fade(t)
        for k in range(self.passes):
            u = ramp(t, self.t_in + k * self.dur * 0.6, self.dur)
            if not 0 < u < 1 or a <= 0:
                continue
            bw = (x1 - x0) * 0.22
            cx = x0 - bw + (x1 - x0 + 2 * bw) * ease_in_out(u)
            g = skia.GradientShader.MakeLinear([skia.Point(cx - bw, y0), skia.Point(cx + bw, y0)],
                                               [color(GOLD_HI, 0.0), color((255, 250, 225), 0.75 * a), color(GOLD_HI, 0.0)],
                                               [0.0, 0.5, 1.0])
            p = skia.Paint(); p.setShader(g); p.setBlendMode(skia.BlendMode.kScreen)
            c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x1, y1), self.radius, self.radius),
                                  skia.ClipOp.kIntersect, True)
            c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), p)
            c.restore()


# ====================================================================== stage 3 (chapters IV and V)

def _lit_trace(c, path, wd, a, v):
    """a copper trace's blue glow (v = how lit, 0..1)"""
    if v <= 0:
        return
    g = paint(ACCENT, 0.3 * a * v, stroke=wd * 5, blur=wd * 1.6); g.setStrokeJoin(skia.Paint.kRound_Join)
    c.drawPath(path, g)
    q = paint(ACCENT, a * v, stroke=wd); q.setStrokeJoin(skia.Paint.kRound_Join); q.setStrokeCap(skia.Paint.kRound_Cap)
    c.drawPath(path, q)


class DelayLine(Item):
    """ch4 A: a serpentine delay line (a PCB length-matching meander): `rows` runs of `per_row` square test pads (one pad =
    one day) joined end to end (left -> right, then right -> left, ...). From t_run0 to t_run1 a blue signal bead runs
    the line and every pad it passes lights SIGNAL BLUE (a day gone by). Laid out dark (copper trace, tin pads) from t_in.
    DelayLine(x0, y0, per_row, rows, pitch, row_gap, t_in, t_run0, t_run1, pad=80, lead=180, width=20)
    (x0, y0) = centre of the first pad; start() / end() = the two ends of the line (for Wire to the chips)."""
    z = 34

    def __init__(self, x0, y0, per_row, rows, pitch, row_gap, t_in, t_run0, t_run1, pad=80, lead=180, width=20, t_out=None,
                 z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.y0, self.n, self.rows, self.pitch, self.rg = x0, y0, per_row, rows, pitch, row_gap
        self.t0, self.t1, self.pad, self.lead, self.wd = t_run0, t_run1, pad, lead, width
        b = min(row_gap / 2, pitch * 0.7)
        pts, self.pad_pts = [], []
        xl, xr = x0, x0 + (per_row - 1) * pitch
        for r in range(rows):
            y = y0 + r * row_gap
            ltr = r % 2 == 0
            xs = [x0 + k * pitch for k in range(per_row)]
            if not ltr:
                xs = xs[::-1]
            if r == 0:
                pts.append((xl - lead, y))
            for x in xs:
                pts.append((x, y)); self.pad_pts.append((x, y))
            if r < rows - 1:
                xe = xr if ltr else xl
                s_ = 1 if ltr else -1
                ny = y + row_gap
                pts += [(xe + s_ * pitch * 0.5, y), (xe + s_ * (pitch * 0.5 + b), y + b), (xe + s_ * (pitch * 0.5 + b), ny - b),
                        (xe + s_ * pitch * 0.5, ny)]
            else:
                pts.append(((xr + lead) if ltr else (xl - lead), y))
        self.pts = pts
        self.cum = _poly_len(pts)
        self.pad_s = []                                         # arc length of each pad along the line
        j = 0
        for (px, py) in self.pad_pts:
            while not (abs(pts[j][0] - px) < 1e-6 and abs(pts[j][1] - py) < 1e-6):
                j += 1
            self.pad_s.append(self.cum[j])

    def start(self):
        return self.pts[0]

    def end(self):
        return self.pts[-1]

    def pad_xy(self, i):
        return self.pad_pts[i]

    def s_at(self, t):
        return self.cum[-1] * clamp((t - self.t0) / max(1e-6, self.t1 - self.t0))

    def check_rect(self, res):
        xs = [p[0] for p in self.pts]; ys = [p[1] for p in self.pts]
        return (min(xs), min(ys) - self.pad / 2, max(xs), max(ys) + self.pad / 2), "Sign DelayLine"

    def bounds(self, res):
        xs = [p[0] for p in self.pts]; ys = [p[1] for p in self.pts]
        return skia.Rect.MakeLTRB(min(xs) - 400, min(ys) - 400, max(xs) + 400, max(ys) + 400)

    def cues(self):
        return [("ticks", self.t0, 0.45, {})] if (self.sfx and self.t0 > 0.05) else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        L_ = self.cum[-1]
        path = _poly_path(self.pts, 0, L_, self.cum)
        p = paint(BUS, a, stroke=self.wd); p.setStrokeJoin(skia.Paint.kRound_Join); p.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawPath(path, p)
        s = self.s_at(t) if t >= self.t0 else 0.0
        if s > 0:
            _lit_trace(c, _poly_path(self.pts, 0, s, self.cum), self.wd, a, 1.0)
        w = self.pad
        for i, (px, py) in enumerate(self.pad_pts):
            R = skia.Rect.MakeXYWH(px - w / 2, py - w / 2, w, w)
            c.drawRoundRect(R.makeOffset(6, 10), 10, 10, paint((0, 0, 0), 0.4 * a, blur=10))
            c.drawRoundRect(R, 10, 10, paint(TIN, 0.9 * a))
            c.drawRoundRect(R.makeInset(w * 0.2, w * 0.2), 6, 6, paint((52, 62, 66), a))
            if t >= self.t0 and s >= self.pad_s[i] - 1:
                ts_ = self.t0 + (self.t1 - self.t0) * self.pad_s[i] / L_
                v = ramp(t, ts_, 0.15)
                pop = 1.0 + 0.25 * (1 - ease_out_cubic(ramp(t, ts_, 0.25)))
                c.save(); c.translate(px, py); c.scale(pop, pop)
                c.drawRoundRect(skia.Rect.MakeXYWH(-w / 2, -w / 2, w, w), 10, 10, paint(ACCENT_FILL, a * v))
                c.drawRoundRect(skia.Rect.MakeXYWH(-w * 0.36, -w * 0.4, w * 0.5, w * 0.16), 4, 4, paint(ACCENT_GLOW, 0.6 * a * v))
                c.drawRoundRect(skia.Rect.MakeXYWH(-w / 2, -w / 2, w, w).makeOutset(8, 8), 14, 14,
                                paint(ACCENT, 0.4 * a * v, stroke=6))
                c.restore()
        if self.t0 <= t <= self.t1 + 0.25:
            bx, by = _poly_point(self.pts, self.cum, s)
            _glow(c, bx, by, self.wd * 1.3, a * (1 - ramp(t, self.t1, 0.25)))


class LedMatrix(Item):
    """ch4 B: a dot-matrix display part: rows x cols SMD LEDs on a dark package (one LED = one in 100). fills=[(t, n, dur)]
    lights the first n LEDs (reading order) SIGNAL BLUE, sweeping over dur; lit_t lights the package's silkscreen frame.
    LedMatrix(x, y, cols, rows, pitch, t_in, fills=(), lit_t=None, r=None, order="cols")  (x, y = top-left of the
    package; order "cols" fills column by column, so 50 of 100 = the left half, "rows" in reading order)
    width(), height() = the package's size; led_xy(i) = centre of LED i (in fill order)."""
    z = 34

    def __init__(self, x, y, cols, rows, pitch, t_in, fills=(), lit_t=None, r=None, order="cols", t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.cols, self.rows, self.pitch, self.fills, self.lit_t = x, y, cols, rows, pitch, list(fills), lit_t
        self.order = order
        self.r = r or pitch * 0.3
        self.m = pitch * 0.55                                    # the package's margin around the LEDs

    def width(self):
        return self.cols * self.pitch + 2 * self.m - self.pitch * 0.0

    def height(self):
        return self.rows * self.pitch + 2 * self.m

    def led_xy(self, i):
        col, row = (i // self.rows, i % self.rows) if self.order == "cols" else (i % self.cols, i // self.cols)
        return (self.x + self.m + (col + 0.5) * self.pitch, self.y + self.m + (row + 0.5) * self.pitch)

    def check_rect(self, res):
        return (self.x - 40, self.y - 40, self.x + self.width() + 40, self.y + self.height() + 40), "Sign LedMatrix"

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 300, self.y - 300, self.width() + 600, self.height() + 600)

    def cues(self):
        return [("ticks", tf, 0.45, {}) for (tf, n, d) in self.fills if tf > 0.05] if self.sfx else []

    def _lit_at(self, i, t):
        """when LED i lights (None = never by t)"""
        ts_ = None
        for (tf, n, d) in self.fills:
            if i < n:
                tt = tf + d * i / max(1, n)
                if ts_ is None or tt < ts_:
                    ts_ = tt
        return ts_

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        W, H = self.width(), self.height()
        R = skia.Rect.MakeXYWH(self.x, self.y, W, H)
        c.drawRoundRect(R.makeOffset(14, 22), 22, 22, paint((0, 0, 0), 0.45 * a, blur=28))
        c.drawRoundRect(R, 22, 22, paint(CHIP, a))
        c.drawRoundRect(R.makeInset(12, 12), 14, 14, paint(CHIP_HI, 0.4 * a, stroke=5))
        lit = ramp(t, self.lit_t, 0.3) if self.lit_t is not None else 0.0
        c.drawRoundRect(R.makeOutset(30, 30), 26, 26, paint(SILK, 0.45 * a, stroke=7))
        if lit > 0:
            c.drawRoundRect(R.makeOutset(30, 30), 26, 26, paint(ACCENT, 0.9 * a * lit, stroke=10))
        rr = self.r
        for i in range(self.cols * self.rows):
            x, y = self.led_xy(i)
            c.drawCircle(x, y, rr * 1.18, paint((14, 16, 18), a))
            c.drawCircle(x, y, rr, paint((44, 56, 64), a))
            ts_ = self._lit_at(i, t)
            if ts_ is not None and t >= ts_:
                v = ramp(t, ts_, 0.12)
                c.drawCircle(x, y, rr * 2.1, paint(ACCENT, 0.22 * a * v, blur=rr * 0.9))
                c.drawCircle(x, y, rr, paint(ACCENT_FILL, a * v))
                c.drawCircle(x, y, rr * 0.62, paint(ACCENT, a * v))
                c.drawCircle(x - rr * 0.28, y - rr * 0.3, rr * 0.3, paint((235, 250, 255), 0.85 * a * v))


class RateTrace(Item):
    """ch4 C: a rate history etched on the board like a scope trace: a silkscreen baseline with the year under each
    point, an optional dashed guide level, one via (test point) per year at its value; the trace runs to each point in
    SIGNAL BLUE as that point's time comes, the via lights and its label (the value, from facts) appears at once.
    RateTrace(x0, y0, w, h, points=[(xlabel, value, t, label, style[, t_seg])], vmin, vmax, t_in, guide=(value, label, t),
              label_size=96, year_size=90, seg_dur=0.45)   (x0, y0) = top-left of the plot; style 'key' = big blue label,
    'ink' = white, 'mute', 'blue' (label size, blue), 'none' (no label: the via lights only); t_seg = when the trace INTO
    the point arrives (default t). pt_xy(i) = a point's position."""
    z = 33

    def __init__(self, x0, y0, w, h, points, vmin, vmax, t_in, guide=None, label_size=96, year_size=90, seg_dur=0.45,
                 key_size=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.y0, self.w, self.h, self.points, self.vmin, self.vmax = x0, y0, w, h, list(points), vmin, vmax
        self.guide, self.ls, self.ys, self.seg_dur = guide, label_size, year_size, seg_dur
        self.ks = key_size or label_size * 1.5
        n = len(self.points)
        self.xs = [x0 + w * (i + 0.5) / n for i in range(n)]

    def vy(self, v):
        return self.y0 + self.h - (v - self.vmin) / (self.vmax - self.vmin) * self.h

    def pt_xy(self, i):
        return self.xs[i], self.vy(self.points[i][1])

    def texts_for_check(self, res):
        out = [("RATE-YEAR " + p[0], self.ys, "cond", (self.xs[i], self.y0 + self.h)) for i, p in enumerate(self.points)]
        out += [("RATE " + p[3], self.ks if p[4] == "key" else self.ls, "cond", self.pt_xy(i)) for i, p in enumerate(self.points)]
        return out

    def check_rect(self, res):
        return (self.x0, self.y0 - self.ks, self.x0 + self.w, self.y0 + self.h + self.ys * 1.6), "Sign RateTrace"

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x0 - 400, self.y0 - 500, self.w + 800, self.h + 900)

    def cues(self):
        return [("pop", p[2], 0.4, {}) for p in self.points if p[2] > 0.05] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        yb = self.y0 + self.h
        # the silkscreen frame: baseline, a left rail with small ticks every 1 %, year ticks
        sp = paint(SILK, 0.7 * a, stroke=8)
        c.drawLine(self.x0, yb + 40, self.x0 + self.w, yb + 40, sp)
        for i, p in enumerate(self.points):
            x = self.xs[i]
            c.drawLine(x, yb + 40, x, yb + 70, sp)
            v = ramp(t, p[2], 0.3)
            rgb = tuple(int(GHOST[k] + (INK[k] - GHOST[k]) * v) for k in range(3))
            draw_text(c, res, p[0], x, yb + 70 + self.ys * 0.95, self.ys, "cond", rgb, a, 0.06, "center")
            dp = paint(GHOST, 0.55 * a, stroke=5); dp.setPathEffect(skia.DashPathEffect.Make([18, 16], 0))
            c.drawLine(x, yb + 30, x, self.vy(p[1]) + 40, dp)
        if self.guide:
            gv, glab, gt = self.guide
            u = ease_out_cubic(ramp(t, gt, 0.5))
            gy = self.vy(gv)
            gp = paint(GHOST, 0.9 * a, stroke=7); gp.setPathEffect(skia.DashPathEffect.Make([34, 22], 0))
            c.drawLine(self.x0, gy, self.x0 + self.w, gy, gp)
            if u > 0:
                lp = paint(ACCENT, 0.9 * a * u, stroke=8); lp.setPathEffect(skia.DashPathEffect.Make([34, 22], 0))
                c.drawLine(self.x0, gy, self.x0 + self.w * u, gy, lp)
            gv_ = ramp(t, gt, 0.3)
            grgb = tuple(int(GHOST[k] + (ACCENT[k] - GHOST[k]) * gv_) for k in range(3))
            draw_text(c, res, glab, self.x0, gy - 26, self.ls, "cond", grgb, a, 0.04, "left")     # on the level, at its start
        # the trace, point to point
        for i in range(1, len(self.points)):
            ti = self.points[i][5] if len(self.points[i]) > 5 else self.points[i][2]
            u = ease_in_out(ramp(t, ti - self.seg_dur, self.seg_dur))
            if u <= 0:
                continue
            (xa, ya), (xb, yb_) = self.pt_xy(i - 1), self.pt_xy(i)
            pth = skia.Path(); pth.moveTo(xa, ya); pth.lineTo(xa + (xb - xa) * u, ya + (yb_ - ya) * u)
            _lit_trace(c, pth, 20, a, 1.0)
        for i, p in enumerate(self.points):
            x, y = self.pt_xy(i)
            lit = ramp(t, p[2], 0.2)
            c.drawCircle(x, y, 34, paint(TIN, a))
            c.drawCircle(x, y, 18, paint((40, 52, 58), a))
            if lit > 0:
                _glow(c, x, y, 20, a * lit)
                pop = 1.0 + 0.3 * (1 - ease_out_cubic(ramp(t, p[2], 0.3)))
                st = p[4]
                if st != "none":
                    sz = (self.ks if st == "key" else self.ls) * pop
                    rgb = ACCENT if st in ("key", "blue") else (INK if st == "ink" else MUTE)
                    draw_text(c, res, p[3], x, y - 70, sz, "cond", rgb, a * lit, 0.03, "center")


class StackBar(Item):
    """ch4 F: a 100 % bar etched as a silkscreen outline on the board, split into segments that fill on their words:
    segs=[(frac, style, t)] left to right; style 'lit' (signal blue), 'gold', 'silk' (pale), 'dim' (a dull copper pour), None (stays
    empty). seg_x(k) = (x0, x1) of segment k. StackBar(x0, y, w, h, t_in, segs, dur=0.4)  (y = the bar's centre line)"""
    z = 33

    def __init__(self, x0, y, w, h, t_in, segs, dur=0.4, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.y, self.w, self.h, self.segs, self.dur = x0, y, w, h, list(segs), dur

    def seg_x(self, k):
        a = self.x0 + self.w * sum(f for f, _, _ in self.segs[:k])
        return a, a + self.w * self.segs[k][0]

    def check_rect(self, res):
        return (self.x0 - 30, self.y - self.h / 2 - 30, self.x0 + self.w + 30, self.y + self.h / 2 + 30), "Sign StackBar"

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x0 - 300, self.y - self.h - 300, self.w + 600, self.h * 2 + 600)

    def cues(self):
        return [("pop", t_, 0.4, {}) for (_, st, t_) in self.segs if st and t_ is not None and t_ > 0.05] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        h = self.h
        top = self.y - h / 2
        R = skia.Rect.MakeXYWH(self.x0, top, self.w, h)
        c.drawRoundRect(R, 16, 16, paint(MASK_DK, 0.9 * a))
        for k, (f, st, t_) in enumerate(self.segs):
            if not st or t_ is None:
                continue
            u = ease_out_cubic(ramp(t, t_, self.dur))
            if u <= 0:
                continue
            x0, x1 = self.seg_x(k)
            r_ = skia.Rect.MakeLTRB(x0 + 6, top + 6, x0 + 6 + (x1 - x0 - 12) * u, top + h - 6)
            if st == "lit":
                c.drawRoundRect(r_.makeOutset(10, 10), 14, 14, paint(ACCENT, 0.3 * a, blur=16))
                c.drawRoundRect(r_, 10, 10, paint(ACCENT_FILL, a))
                c.drawRoundRect(skia.Rect.MakeLTRB(r_.left() + 10, top + h * 0.12, r_.right() - 10, top + h * 0.24), 6, 6,
                                paint(ACCENT_GLOW, 0.5 * a))
            elif st == "gold":
                c.drawRoundRect(r_, 10, 10, paint(GOLD, a))
                c.drawRoundRect(skia.Rect.MakeLTRB(r_.left() + 10, top + h * 0.12, r_.right() - 10, top + h * 0.24), 6, 6,
                                paint(GOLD_HI, 0.5 * a))
            elif st == "silk":
                c.drawRoundRect(r_, 10, 10, paint((196, 206, 196), 0.92 * a))
            else:
                c.drawRoundRect(r_, 10, 10, paint(TRACE_HI, 0.85 * a))
        for k in range(1, len(self.segs)):                       # silkscreen dividers between segments
            x, _ = self.seg_x(k)
            c.drawLine(x, top - 18, x, top + h + 18, paint(SILK, 0.6 * a, stroke=6))
        c.drawRoundRect(R, 16, 16, paint(SILK, 0.75 * a, stroke=8))


class Ribbon(Item):
    """ch4 F: a copper pour joining a segment of one bar to a segment of another (a Sankey band on the board): from
    [a0, a1] at ya down to [b0, b1] at yb, with S-curved edges; it pours down over dur from t_in (dull copper) and turns
    SIGNAL BLUE at lit_t (translucent, lit edges). Ribbon(a0, a1, ya, b0, b1, yb, t_in, lit_t=None, dur=0.5)"""
    z = 31

    def __init__(self, a0, a1, ya, b0, b1, yb, t_in, lit_t=None, dur=0.5, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.a0, self.a1, self.ya, self.b0, self.b1, self.yb, self.lit_t, self.dur = a0, a1, ya, b0, b1, yb, lit_t, dur

    def bounds(self, res):
        return skia.Rect.MakeLTRB(min(self.a0, self.b0) - 200, self.ya - 200, max(self.a1, self.b1) + 200, self.yb + 200)

    def _edge(self, xa, xb):
        p = skia.Path(); m = (self.ya + self.yb) / 2
        p.moveTo(xa, self.ya); p.cubicTo(xa, m, xb, m, xb, self.yb)
        return p

    def draw(self, c, res, t):
        u = ease_in_out(ramp(t, self.t_in, self.dur)); a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        m = (self.ya + self.yb) / 2
        p = skia.Path()
        p.moveTo(self.a0, self.ya); p.lineTo(self.a1, self.ya)
        p.cubicTo(self.a1, m, self.b1, m, self.b1, self.yb); p.lineTo(self.b0, self.yb)
        p.cubicTo(self.b0, m, self.a0, m, self.a0, self.ya); p.close()
        c.save()
        c.clipRect(skia.Rect.MakeLTRB(min(self.a0, self.b0) - 50, self.ya - 5, max(self.a1, self.b1) + 50,
                                      self.ya + (self.yb - self.ya) * u + 5))
        v = ramp(t, self.lit_t, 0.35) if self.lit_t is not None else 0.0
        c.drawPath(p, paint(TRACE_HI, 0.55 * a * (1 - v)))
        if v > 0:
            c.drawPath(p, paint(ACCENT_FILL, 0.42 * a * v))
        for xa, xb in ((self.a0, self.b0), (self.a1, self.b1)):
            e = self._edge(xa, xb)
            c.drawPath(e, paint(BUS_HI, 0.7 * a * (1 - v), stroke=8))
            if v > 0:
                c.drawPath(e, paint(ACCENT, 0.95 * a * v, stroke=9))
        c.restore()


class LoopBus(Item):
    """ch5 C: a closed loop of three parallel traces (an ellipse): copper from t_in; arcs light SIGNAL BLUE in order
    (lit=[(a0, a1, t)] in turns of the loop: 0 = top, 0.25 = right, clockwise), each arc drawing on over 0.45 s with a
    chevron at its end; from beads_t gold pads (money) run round and round (one lap = period s).
    LoopBus(cx, cy, rx, ry, t_in, lit=(), beads_t=None, period=3.0, n_beads=4, width=18, gap=44, head_gap=0.06,
            laps=[(t, dur)])  head_gap: the chevron stops this far (turns) short of the arc's end (the next chip sits
    there); laps: one blue bead runs a whole lap from t over dur (the loop closing).
    point(a) = the loop's centre line at turn fraction a (place the chips there)."""
    z = 32

    def __init__(self, cx, cy, rx, ry, t_in, lit=(), beads_t=None, period=3.0, n_beads=4, width=18, gap=44, head_gap=0.06,
                 laps=(), t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.head_gap, self.laps = head_gap, list(laps)
        self.cx, self.cy, self.rx, self.ry, self.lit, self.beads_t = cx, cy, rx, ry, list(lit), beads_t
        self.period, self.nb, self.wd, self.gap = period, n_beads, width, gap

    def point(self, a, off=0.0):
        th = a * 2 * math.pi
        return self.cx + (self.rx + off) * math.sin(th), self.cy - (self.ry + off) * math.cos(th)

    def _path(self, a0, a1, off=0.0, n=None):
        n = n or max(8, int(abs(a1 - a0) * 360))
        p = skia.Path()
        for k in range(n + 1):
            x, y = self.point(a0 + (a1 - a0) * k / n, off)
            (p.moveTo if k == 0 else p.lineTo)(x, y)
        return p

    def check_rect(self, res):
        return (self.cx - self.rx - 80, self.cy - self.ry - 80, self.cx + self.rx + 80, self.cy + self.ry + 80), "Sign Loop"

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.cx - self.rx - 400, self.cy - self.ry - 400, 2 * self.rx + 800, 2 * self.ry + 800)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        offs = (-self.gap, 0.0, self.gap)
        for o in offs:
            p = paint(BUS, a, stroke=self.wd); p.setStrokeJoin(skia.Paint.kRound_Join)
            c.drawPath(self._path(0, 1, o, 720), p)
        for (a0, a1, tl) in self.lit:
            u = ease_in_out(ramp(t, tl, 0.45))
            if u <= 0:
                continue
            ae = a0 + (a1 - a0) * u
            for o in offs:
                _lit_trace(c, self._path(a0, ae, o), self.wd, a, 1.0)
            # a chevron at the arc's head (the direction of travel), short of the next chip
            ah = min(ae, a1 - self.head_gap)
            x, y = self.point(ah)
            x2, y2 = self.point(ah + 0.004)
            ang = math.atan2(y2 - y, x2 - x)
            _arrowhead(c, x, y, ang, 120, ACCENT, a * min(1.0, u * 3))
        for (tl, dl) in self.laps:
            u = ramp(t, tl, dl)
            if 0 < u < 1:
                bx, by = self.point(ease_in_out(u))
                _glow(c, bx, by, self.wd * 1.6, a * min(1.0, u * 8, (1 - u) * 8))
        if self.beads_t is not None and t >= self.beads_t:
            ph = (t - self.beads_t) / self.period
            fade_ = min(1.0, (t - self.beads_t) * 4)
            for k in range(self.nb):
                ab = (ph + k / self.nb) % 1.0
                bx, by = self.point(ab)
                bw = 64
                for j in range(3):
                    bx_, by_ = self.point((ab - j * 0.012) % 1.0)
                    draw_pad(c, bx_ - bw / 2, by_ - bw / 2, bw, "gold", a * fade_)


# ====================================================================== stage 4 (chapter VI and the finale)

class DecapChip(Item):
    """6A: an IC whose lid comes off ("look inside"): a dark package with tin pins on four sides, its name etched on the lid
    (GHOST until lit_t, then INK; the pin-1 LED glows); at open_t the lid's middle fades away over 0.6 s and shows the
    cavity: a gold seal ring, the die (dark silicon with a faint grid, bond pads) and gold bond wires; the name moves into
    the package's top band. die() = the die's rect (l, t, r, b): put what is inside there (an item with z above 39).
    DecapChip(x, y, w, h, t_in, name, sub=None, lit_t=None, open_t=None, name_size=150, band=0.17)"""
    z = 39

    def __init__(self, x, y, w, h, t_in, name, sub=None, lit_t=None, open_t=None, name_size=150, band=0.17, sub_size=90,
                 t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.name, self.sub = x, y, w, h, name, sub
        self.lit_t, self.open_t, self.name_size, self.band, self.sub_size = lit_t, open_t, name_size, band, sub_size
        self.pl = 80.0

    def cavity(self):
        l, t = self.x - self.w / 2, self.y - self.h / 2
        return (l + self.w * 0.045, t + self.h * self.band, l + self.w * 0.955, t + self.h * 0.95)

    def die(self):
        l, t, r, b = self.cavity()
        return (l + 70, t + 60, r - 70, b - 60)

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2 + 400)

    def check_rect(self, res):
        return (self.x - self.w / 2 - self.pl, self.y - self.h / 2 - self.pl, self.x + self.w / 2 + self.pl,
                self.y + self.h / 2 + self.pl), "Sign DecapChip"

    def texts_for_check(self, res):
        out = [("CHIP " + self.name, self._band_size(res), "cond", (self.x, self.y - self.h / 2))]
        if self.sub:
            out.append(("CHIP-SUB " + self.sub, self.sub_size, "cond", (self.x, self.y + self.h / 2)))
        return out

    def _band_size(self, res):
        return min(self.h * self.band * 0.55, kit.fit(res, self.name, self.w * 0.8, "cond", 0.06))

    def cues(self):
        out = []
        if self.sfx and self.lit_t is not None and self.lit_t > 0.05:
            out.append(("pop", self.lit_t, 0.4, {}))
        if self.sfx and self.open_t is not None and self.open_t > 0.05:
            out.append(("slide", self.open_t, 0.3, {}))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        w, h, x, y = self.w, self.h, self.x, self.y
        v = 1.0 if self.lit_t is None else ramp(t, self.lit_t, 0.3)
        o = 0.0 if self.open_t is None else ease_in_out(ramp(t, self.open_t, 0.6))
        R = skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h)
        pp = paint(TIN, a * (0.65 + 0.35 * v)); ph = paint((240, 244, 242), 0.45 * a)
        n_lr, n_tb = max(3, int(h / 95)), max(3, int(w / 95))
        for i in range(n_lr):
            py = R.top() + (i + 0.5) * h / n_lr
            for xx in (R.left() - self.pl, R.right()):
                c.drawRect(skia.Rect.MakeXYWH(xx, py - 17, self.pl, 34), pp)
        for i in range(n_tb):
            px = R.left() + (i + 0.5) * w / n_tb
            for yy in (R.top() - self.pl, R.bottom()):
                c.drawRect(skia.Rect.MakeXYWH(px - 17, yy, 34, self.pl), pp)
                c.drawRect(skia.Rect.MakeXYWH(px - 17, yy, 10, self.pl), ph)
        c.drawRoundRect(R.makeOffset(24, 36), 34, 34, paint((0, 0, 0), 0.5 * a, blur=50))
        c.drawRoundRect(R, 34, 34, paint(CHIP, a))
        cl, ct, cr, cb = self.cavity()
        C = skia.Rect.MakeLTRB(cl, ct, cr, cb)
        if o > 0:                                                # the cavity, under the lid
            c.drawRoundRect(C, 24, 24, paint((14, 16, 18), a))
            c.drawRoundRect(C.makeInset(14, 14), 18, 18, paint(GOLD, a * o, stroke=22))
            dl, dt, dr, db = self.die()
            D = skia.Rect.MakeLTRB(dl, dt, dr, db)
            for k in range(0, int((dr - dl) / 120) + 1):             # bond wires from the die's edge to the seal ring
                xx = dl + 60 + k * 120
                if xx > dr - 40:
                    break
                for (y0, y1) in ((dt, ct + 30), (db, cb - 30)):
                    c.drawLine(xx, y0, xx + (xx - (dl + dr) / 2) * 0.04, y1, paint(GOLD_HI, 0.55 * a * o, stroke=5))
            g = skia.GradientShader.MakeLinear([skia.Point(dl, dt), skia.Point(dr, db)],
                                               [color((58, 64, 74), a * o), color((34, 38, 46), a * o)], [0.0, 1.0])
            gp = skia.Paint(); gp.setShader(g); c.drawRoundRect(D, 10, 10, gp)
            lp = paint((90, 100, 112), 0.22 * a * o, stroke=3)
            xx = dl + 80
            while xx < dr:
                c.drawLine(xx, dt + 10, xx, db - 10, lp); xx += 80
            yy = dt + 80
            while yy < db:
                c.drawLine(dl + 10, yy, dr - 10, yy, lp); yy += 80
            c.drawRoundRect(D, 10, 10, paint((120, 130, 140), 0.5 * a * o, stroke=6))
        # the lid: everything outside the cavity always; the cavity part fades away as it opens
        g = skia.GradientShader.MakeLinear([skia.Point(R.left(), R.top()), skia.Point(R.right(), R.bottom())],
                                           [color(CHIP_HI, 0.6 * a), color(CHIP, 0.0), color((0, 0, 0), 0.3 * a)], [0.0, 0.5, 1.0])
        c.save()
        c.clipRect(C, skia.ClipOp.kDifference)
        lp = skia.Paint(); lp.setShader(g); c.drawRoundRect(R, 34, 34, lp)
        c.restore()
        if o < 1:
            c.save(); c.clipRect(C)
            c.drawRoundRect(R, 34, 34, paint(CHIP, a * (1 - o)))
            lp2 = skia.Paint(); lp2.setShader(g); lp2.setAlphaf(1 - o); c.drawRoundRect(R, 34, 34, lp2)
            c.restore()
        c.drawRoundRect(R.makeInset(18, 18), 24, 24, paint(CHIP_HI, 0.4 * a, stroke=6))
        rgb = tuple(int(GHOST[i] + (INK[i] - GHOST[i]) * v) for i in range(3))
        nsz = min(self.name_size, kit.fit(res, self.name, w * 0.8, "cond", 0.05))
        if o < 1:
            draw_text(c, res, self.name, x, y + nsz * 0.36, nsz, "cond", rgb, a * (1 - o), 0.05, "center")
        if o > 0:
            bs = self._band_size(res)
            draw_text(c, res, self.name, x, R.top() + h * self.band / 2 + bs * 0.36, bs, "cond", rgb, a * o, 0.06, "center")
        lx, ly, lr = R.left() + 60, R.top() + 60, 24
        c.drawCircle(lx, ly, lr, paint((40, 54, 62), a))
        if v > 0:
            _glow(c, lx, ly, lr, a * v)
        if self.sub:
            srgb = tuple(int(GHOST[i] + (MUTE[i] - GHOST[i]) * v) for i in range(3))
            draw_text(c, res, self.sub, x, R.bottom() + self.pl + 60 + self.sub_size * 0.7, self.sub_size, "cond", srgb, a, 0.07,
                      "center")


class ZoneGlow(Item):
    """The finale: outlines lit SIGNAL BLUE round some of the board's zones (seen from far away: the stations a line is
    about). rects=[(x, y, w, h)] (centres); width in world px (from far away: hundreds). ZoneGlow(rects, t_in, t_out, width)"""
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
            c.drawRoundRect(R, 120, 120, paint(ACCENT, 0.30 * a))
            c.drawRoundRect(R, 120, 120, paint(ACCENT, 0.55 * a, stroke=self.wd * 2.2, blur=self.wd * 1.2))
            c.drawRoundRect(R, 120, 120, paint(ACCENT_GLOW, a, stroke=self.wd))


class BusRun(Item):
    """The finale: a train of gold pads (money) running the whole bus from arc length s0 to s1 over dur (board.point),
    each with a soft glow. BusRun(board, s0, s1, t_in, dur, n=10, size=300, spacing=1400)"""
    z = 97

    def __init__(self, board, s0, s1, t_in, dur, n=10, size=300, spacing=1400, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.board, self.s0, self.s1, self.dur, self.n, self.size, self.spacing = board, s0, s1, dur, n, size, spacing

    def visible(self, t):
        return self.t_in - 0.01 <= t < self.t_in + self.dur + 0.6

    def bounds(self, res):
        return None

    def draw(self, c, res, t):
        u = ramp(t, self.t_in, self.dur)
        if u <= 0 or t > self.t_in + self.dur + 0.5:
            return
        head = self.s0 + (self.s1 - self.s0) * ease_in_out(u)
        tail_fade = 1.0 - ramp(t, self.t_in + self.dur, 0.5)
        for k in range(self.n):
            s = head - k * self.spacing
            if s < self.s0:
                break
            bx, by = self.board.point(s)
            a = (1.0 - k / self.n) * tail_fade
            _glow(c, bx, by, self.size * 0.5, 0.55 * a, rgb=GOLD)
            draw_pad(c, bx - self.size / 2, by - self.size / 2, self.size, "gold", a)
