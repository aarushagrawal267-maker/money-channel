"""The surfaces and props of this film: THE CLIMBING WALL AFTER CLOSING (a tall indoor climbing wall seen straight on
at night: textured charcoal plywood panels with a T-nut grid, resin holds of other routes, a few birch volumes, chalk,
blue crash mats along the foot). scene.py draws the story: the S&P 500 route (orange holds and a rope), the tape bands,
the vinyl lettering, the tape tags and the light. This file makes the textures (tiled with drawImageRect, never an
image shader), the whole static wall as one image, the route-hold sprites and the soft shadows. No gym, brand or hold
maker's marks.

World geometry (world px; x right, y down): the floor (top of the mats) is y = 0; height on the wall is money:
1% of the old high = U px (facts.U = 40), so the old high (100%) is y = -4000. Three wall faces, each 3,300-3,600 wide:
  B  the rule          x -6300 .. -3000  (a $100 column of tape)
  C  the S&P 500       x -1800 ..  1800  (the hook, frame 0; the route of holds; the column; the bands)
  D  the ladder        x  3000 ..  6300  (the grade board and the lesson tags)
with two darker corner strips between them (-3000 .. -1800, 1800 .. 3000).

Writes (once; --force redoes it) into assets/prep/:
  paint.png     textured charcoal wall paint (sand grit, roller mottling), seamless, 1024 px = PAINT_TILE world px (RGB).
  wall.png      everything static on the wall in one image (RGBA; WALL_RECT world px at WPX world px per texel):
                panel seams, T-nuts, background holds (muted blue / purple / pink / white / black, never the story's
                orange, red or green), birch volumes on the corner strips, chalk, the corner shading, and the crash
                mats below y = 0 (opaque).
  hold0..5.png  route-hold sprites, safety orange, lit from the top, chalked (RGBA, 256 px).
  tape.png      cloth tape weave (RGBA luminance, seamless, 256 px) for the bands and tags.
  shadow.png    a soft round contact shadow (RGBA, 128 px).
  rshadow.png   a soft rounded-rect shadow (RGBA, 256 x 128).

    python3 films/183_loss_recovery_math/make_board.py [--force] [name ...]
"""
import math
import pathlib
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

U = F.U                                  # world px per 1% of the old high
Y_HIGH = -100 * U                        # the old high on the wall
WALL_TOP = -7000.0
MAT_H = 820.0                            # the crash mats' front face below the floor line
FACES = dict(B=(-6300.0, -3000.0), C=(-1800.0, 1800.0), D=(3000.0, 6300.0))
CORNERS = [(-3000.0, -1800.0), (1800.0, 3000.0)]
WALL_RECT = (-7200.0, WALL_TOP, 7200.0, MAT_H)
WPX = 3.0                                # world px per texel of wall.png
PAINT_TILE = 1500.0
PANEL_W, PANEL_H = 660.0, 1320.0         # a 1.2 x 2.4 m panel at 550 px per metre
TNUT = 110.0                             # the T-nut grid

# where the story's type and columns go (no background holds there): (x0, y0, x1, y1)
XB = -4650.0
XD = 4650.0
COL_W = 1000.0
B_COL = (-5350.0, -4350.0)               # the rule's column of tape
C_COL = (-1750.0, -750.0)                # the S&P 500 column (what was left, stacked)
RX0, RX1 = -520.0, 1650.0                # the route: the old high's day .. the new record's day
EXCL = [
    (-6300, -6000, -3000, -4700),        # B heading
    (-6100, -4300, -4250, 200),          # B column + its tick labels
    (-4300, -3600, -2950, -1200),        # B right labels
    (-1800, -6750, 1800, -4850),         # C headline / heading zone
    (-1800, -4900, 1800, -4060),         # C tags above the old high
    (-1800, -4100, -700, 200),           # C column
    (0, -1700, 1350, -850),              # C low tag
    (-700, -900, 1800, -60),             # C time bracket
    (3000, -6750, 6300, -5450),          # D heading
    (3000, -5450, 6300, -2550),          # D rows
    (3000, -2300, 6300, 200),            # E heading + tags
]


def pnoise(h, w, sy, sx, seed):
    """Periodic (tileable) noise, unit std: sy / sx = cut-off in cycles across the tile."""
    rng = np.random.default_rng(seed)
    n = rng.standard_normal((h, w))
    fy = np.fft.fftfreq(h)[:, None] * h / sy
    fx = np.fft.fftfreq(w)[None, :] * w / sx
    out = np.real(np.fft.ifft2(np.fft.fft2(n) * np.exp(-(fx ** 2 + fy ** 2))))
    return ((out - out.mean()) / (out.std() + 1e-9)).astype(np.float32)


def _save(img, name, mode):
    PREP.mkdir(parents=True, exist_ok=True)
    out = PREP / name
    tmp = out.with_suffix(".tmp.png")
    Image.fromarray(img, mode).save(tmp)
    tmp.replace(out)                                   # atomic: render workers may call make() at once
    return out


# ------------------------------------------------------------------ surfaces
def paint(n=1024):
    """Charcoal climbing-wall paint with sand mixed in: grit, a few light grains, faint roller mottling."""
    rng = np.random.default_rng(183)
    base = np.array((70, 72, 77), np.float32)
    grit = pnoise(n, n, 380.0, 380.0, 1)
    fine = pnoise(n, n, 160.0, 160.0, 2)
    mott = pnoise(n, n, 5.0, 3.0, 3)
    img = base[None, None, :] * (1 + 0.07 * grit[..., None] + 0.04 * fine[..., None] + 0.035 * mott[..., None])
    sand = rng.random((n, n))
    img[sand > 0.992] += np.array((34, 34, 32), np.float32)          # light sand grains
    img[sand < 0.006] -= np.array((22, 22, 24), np.float32)          # dark pits
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), "RGB").filter(ImageFilter.GaussianBlur(0.4))
    return _save(np.asarray(im), "paint.png", "RGB")


def tape(n=256):
    """Cloth tape: a fine weave (warp and weft), a little fibre noise. Luminance in RGB (around 1), alpha 255."""
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    weave = 0.5 + 0.25 * np.sin(xx * 2 * math.pi / 8) * np.sin(yy * 2 * math.pi / 8 + 1.0) + \
        0.25 * np.sin((xx + yy) * 2 * math.pi / 32)
    fib = pnoise(n, n, 60.0, 60.0, 21)
    lum = np.clip(0.86 + 0.10 * weave + 0.04 * fib, 0, 1)
    img = np.zeros((n, n, 4), np.uint8)
    img[..., :3] = (lum * 255).astype(np.uint8)[..., None]
    img[..., 3] = 255
    return _save(img, "tape.png", "RGBA")


def _blob(rng, n_pts, r, irregular=0.28):
    ang = np.sort(rng.uniform(0, 2 * math.pi, n_pts))
    ang += np.linspace(0, 0.0, n_pts)
    k = rng.uniform(1 - irregular, 1 + irregular * 0.6, n_pts)
    k = (k + np.roll(k, 1) + np.roll(k, -1)) / 3            # smooth the radius
    sx, sy = rng.uniform(0.75, 1.25), rng.uniform(0.7, 1.1)
    return [(math.cos(a) * r * kk * sx, math.sin(a) * r * kk * sy) for a, kk in zip(ang, k)]


def hold_sprite(rng, r_px, rgb, chalk=0.5, bolt=True):
    """A resin hold seen straight on, lit from above-left: RGBA array (size ~ 2.6 r)."""
    s = int(r_px * 2.8) + 8
    ss = 3                                                   # supersample the shape
    m = Image.new("L", (s * ss, s * ss), 0)
    pts = [((s / 2 + x) * ss, (s / 2 + y) * ss) for x, y in _blob(rng, 14, r_px)]
    ImageDraw.Draw(m).polygon(pts, fill=255)
    m = m.resize((s, s), Image.LANCZOS)
    a = np.asarray(m, np.float32) / 255
    # shading from a blurred height field (the shape, rounded)
    h = np.asarray(m.filter(ImageFilter.GaussianBlur(max(1.0, r_px * 0.35))), np.float32) / 255
    gy, gx = np.gradient(h)
    shade = np.clip(1.0 + (-gx * 0.9 - gy * 1.3) * r_px * 0.9, 0.45, 1.45)
    tex_ = 1 + 0.05 * rng.standard_normal((s, s)).astype(np.float32)
    col = np.array(rgb, np.float32)[None, None, :] * (shade * tex_)[..., None]
    if chalk > 0:                                            # chalk on the upper faces
        up = np.clip(-gy * r_px * 1.6, 0, 1) * (rng.random((s, s)) < 0.55)
        up = np.asarray(Image.fromarray((up * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2)), np.float32) / 255
        col = col * (1 - chalk * up[..., None]) + np.array((238, 238, 232), np.float32) * (chalk * up[..., None])
    out = np.zeros((s, s, 4), np.float32)
    out[..., :3] = col
    out[..., 3] = a * 255
    if bolt:                                                 # the bolt: a dark socket with a steel ring
        cx, cy = s / 2 + rng.uniform(-0.15, 0.15) * r_px, s / 2 + rng.uniform(-0.1, 0.15) * r_px
        yy, xx = np.mgrid[0:s, 0:s].astype(np.float32)
        d = np.hypot(xx - cx, yy - cy)
        rb = max(1.6, r_px * 0.17)
        ring = (d < rb) & (d >= rb * 0.62)
        out[ring, :3] = (150, 152, 156)
        out[d < rb * 0.62, :3] = (26, 26, 28)
    return np.clip(out, 0, 255).astype(np.uint8)


def contact_shadow(sprite, blur, alpha):
    a = Image.fromarray(sprite[..., 3]).filter(ImageFilter.GaussianBlur(blur))
    sh = np.zeros_like(sprite)
    sh[..., 3] = (np.asarray(a, np.float32) * alpha).astype(np.uint8)
    return sh


def _in_excl(x, y, pad=0.0):
    for (x0, y0, x1, y1) in EXCL:
        if x0 - pad <= x <= x1 + pad and y0 - pad <= y <= y1 + pad:
            return True
    return False


def wall():
    """The whole static wall as one image. Coordinates: world -> texel = (x - X0) / WPX."""
    X0, Y0, X1, Y1 = WALL_RECT
    W, H = int((X1 - X0) / WPX), int((Y1 - Y0) / WPX)
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    rng = np.random.default_rng(1183)

    def P(x, y):
        return ((x - X0) / WPX, (y - Y0) / WPX)

    def rect(x0, y0, x1, y1, fill):
        a, b = P(x0, y0)
        c, e = P(x1, y1)
        d.rectangle([a, b, c, e], fill=fill)

    # the corner strips: a darker plane, shaded toward the inside corner, a lit arete edge on each side
    for (cx0, cx1) in CORNERS:
        steps = 40
        for k in range(steps):
            u = k / (steps - 1)
            v = 1 - abs(u - 0.5) * 2                          # 0 at the aretes, 1 in the corner
            rect(cx0 + (cx1 - cx0) * k / steps, WALL_TOP, cx0 + (cx1 - cx0) * (k + 1) / steps + 1, 0,
                 (0, 0, 0, int(70 + 70 * v)))
        for xe in (cx0, cx1):
            rect(xe - 7, WALL_TOP, xe + 7, 0, (170, 172, 176, 150))
            rect(xe + 7, WALL_TOP, xe + 26, 0, (0, 0, 0, 90))
    # panel seams per face (and the corner strips), a dark groove with a light lip
    spans = [(WALL_RECT[0], FACES["B"][1]), FACES["C"], (FACES["D"][0], WALL_RECT[2])] + CORNERS
    for (fx0, fx1) in spans:
        x = fx0
        while x <= fx1 + 1:
            rect(x - 4, WALL_TOP, x + 2, 0, (12, 12, 14, 150))
            rect(x + 2, WALL_TOP, x + 5, 0, (150, 150, 154, 50))
            x += PANEL_W if (fx1 - fx0) > 2000 else (fx1 - fx0) / 2
        y = 0.0
        while y >= WALL_TOP:
            rect(fx0, y - 4, fx1, y + 2, (12, 12, 14, 150))
            rect(fx0, y + 2, fx1, y + 5, (150, 150, 154, 50))
            y -= PANEL_H
    # T-nuts: a dark socket with a faint ring, every TNUT px inside each panel
    r = 7.0
    for (fx0, fx1) in spans:
        x = fx0 + TNUT / 2
        while x < fx1:
            y = -TNUT / 2
            while y > WALL_TOP:
                a, b = P(x, y)
                rr = r / WPX
                d.ellipse([a - rr - 1, b - rr - 1, a + rr + 1, b + rr + 1], fill=(120, 122, 126, 70))
                d.ellipse([a - rr, b - rr, a + rr, b + rr], fill=(10, 10, 12, 200))
                y -= TNUT
            x += TNUT
    # background holds of other routes: muted colours, never orange / red / green
    pal = [(70, 120, 200), (120, 82, 176), (204, 96, 150), (226, 226, 220), (34, 34, 38), (98, 150, 210),
           (150, 120, 190), (190, 190, 182)]
    holds = []
    gx = 330.0
    y = -260.0
    row = 0
    while y > WALL_TOP + 250:
        x = WALL_RECT[0] + 300 + (gx / 2 if row % 2 else 0)
        while x < WALL_RECT[2] - 300:
            px, py = x + rng.uniform(-120, 120), y + rng.uniform(-110, 110)
            if not _in_excl(px, py, 90) and rng.random() < 0.62:
                holds.append((px, py))
            x += gx
        y -= 300.0
        row += 1
    for (px, py) in holds:
        rpx = rng.uniform(34, 80) / WPX * (1.6 if rng.random() < 0.08 else 1.0)
        rgb = pal[rng.integers(len(pal))]
        rgb = tuple(int(c * 0.82) for c in rgb)
        spr = hold_sprite(rng, rpx, rgb, chalk=rng.uniform(0.2, 0.6))
        sh = contact_shadow(spr, rpx * 0.25, 0.55)
        a, b = P(px, py)
        s = spr.shape[0]
        im.alpha_composite(Image.fromarray(sh), (int(a - s / 2 + rpx * 0.18), int(b - s / 2 + rpx * 0.28)))
        im.alpha_composite(Image.fromarray(spr), (int(a - s / 2), int(b - s / 2)))
    # birch volumes on the corner strips: big wooden triangles and wedges, faceted
    for (cx0, cx1) in CORNERS:
        for k, (vy, vs) in enumerate(((-5600, 520), (-3300, 640), (-1300, 470))):
            cx = (cx0 + cx1) / 2 + rng.uniform(-120, 120)
            tri = [(cx - vs * 0.55, vy + vs * 0.45), (cx + vs * 0.55, vy + vs * 0.45), (cx + rng.uniform(-60, 60), vy - vs * 0.6)]
            mid = (cx + rng.uniform(-40, 40), vy + vs * 0.05)
            faces = [((tri[0], tri[1], mid), (196, 160, 112)), ((tri[1], tri[2], mid), (226, 192, 140)),
                     ((tri[2], tri[0], mid), (160, 124, 82))]
            shp = [P(x + 30, y + 46) for x, y in tri]
            d.polygon(shp, fill=(0, 0, 0, 110))
            for pts_, col in faces:
                d.polygon([P(x, y) for x, y in pts_], fill=col + (255,))
            for (p0, p1) in ((tri[0], mid), (tri[1], mid), (tri[2], mid)):
                d.line([P(*p0), P(*p1)], fill=(120, 94, 62, 200), width=2)
    # chalk: faint white smudges here and there, more low down where hands start
    ch = Image.new("L", (W, H), 0)
    dc = ImageDraw.Draw(ch)
    for _ in range(420):
        x, y = rng.uniform(X0, X1), rng.uniform(WALL_TOP, 0) ** 1 * (0.6 + 0.4 * rng.random())
        if _in_excl(x, y, 0):
            continue
        a, b = P(x, y)
        rx, ry = rng.uniform(12, 40), rng.uniform(8, 24)
        dc.ellipse([a - rx, b - ry, a + rx, b + ry], fill=int(rng.uniform(12, 30)))
    ch = ch.filter(ImageFilter.GaussianBlur(9))
    chalk = np.zeros((H, W, 4), np.uint8)
    chalk[..., :3] = 236
    chalk[..., 3] = np.asarray(ch)
    im.alpha_composite(Image.fromarray(chalk))
    # the crash mats along the foot (opaque): blue vinyl, seams every 1,600 px, piping along the top edge
    yy0 = int((0 - Y0) / WPX)
    mats = np.zeros((H - yy0, W, 4), np.float32)
    hh = H - yy0
    vy = np.linspace(0, 1, hh)[:, None]
    base = np.array((28, 48, 98), np.float32)
    mats[..., :3] = base * (1.08 - 0.35 * vy)[..., None]
    noise = pnoise(256, 256, 40, 40, 77)
    reps = (hh // 256 + 1, W // 256 + 1)
    mats[..., :3] *= (1 + 0.04 * np.tile(noise, reps)[:hh, :W])[..., None]
    mats[..., 3] = 255
    mats[: int(18 / WPX), :, :3] = (176, 182, 196)                     # the piping on the top edge
    mats[int(18 / WPX): int(60 / WPX), :, :3] *= 0.7
    xs = np.arange(W) * WPX + X0
    seam = (np.abs(((xs - 400) % 1600) - 800) > 790)
    mats[:, seam, :3] *= 0.45
    mi = Image.fromarray(np.clip(mats, 0, 255).astype(np.uint8), "RGBA")
    im.paste(mi, (0, yy0))
    return _save(np.asarray(im), "wall.png", "RGBA")


ORANGE = (255, 120, 22)


def holds_route():
    rng = np.random.default_rng(31)
    for k in range(6):
        spr = hold_sprite(rng, 78, ORANGE, chalk=0.45)
        canvas = np.zeros((256, 256, 4), np.uint8)
        s = spr.shape[0]
        o = (256 - s) // 2
        canvas[o:o + s, o:o + s] = spr
        _save(canvas, f"hold{k}.png", "RGBA")


def shadow(n=128):
    y, x = np.mgrid[0:n, 0:n]
    r = np.hypot(x - n / 2 + 0.5, y - n / 2 + 0.5) / (n / 2)
    a = np.clip(1 - r, 0, 1) ** 2.2
    img = np.zeros((n, n, 4), np.uint8)
    img[..., 3] = (a * 255).astype(np.uint8)
    return _save(img, "shadow.png", "RGBA")


def rshadow(w=256, h=128):
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).rounded_rectangle([w * 0.18, h * 0.22, w * 0.82, h * 0.78], radius=h * 0.12, fill=255)
    m = m.filter(ImageFilter.GaussianBlur(h * 0.12))
    img = np.zeros((h, w, 4), np.uint8)
    img[..., 3] = np.asarray(m)
    return _save(img, "rshadow.png", "RGBA")


MAKERS = dict(paint=paint, tape=tape, wall=wall, hold0=holds_route, shadow=shadow, rshadow=rshadow)


def make(force=False, names=None):
    for name, fn in MAKERS.items():
        if names and name not in names:
            continue
        if force or not (PREP / f"{name}.png").exists():
            fn()


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    make("--force" in sys.argv, args or None)
    print("textures in", PREP)
