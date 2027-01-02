"""The surfaces of this film: THE FLY-POSTED WALL IN LATE SUN (a sooty brick wall in the alley beside a music venue,
seen straight on, thick with old wheat-pasted gig posters, in low late-afternoon sun). scene.py draws the story (the
fresh posters pasted on, the tickets, the pink fee stubs, the snipes, the paint-marker marks, the light); this file
makes the textures, all tiled with drawImageRect (never an image shader). The old posters carry no words, no letters
and no marks of any band, venue or company: only faded blocks, circles, stripes and bars of colour.

World geometry (world px; x right, y down): the wall runs x -4800 .. 4800 and y -21000 .. 4000; two columns of fresh
posters (centres XL = -2250, XR = +2250).

Writes (once; --force redoes it) into assets/prep/:
  wall.png     the wall, seamless: running-bond brick under layers of weathered, torn gig posters (faded to pastel,
               sun-bleached, paste-stained, torn through to older layers and to the brick in places).
               WALL_TILE_W x WALL_TILE_H world px per tile, RGB.
  paper.png    fresh newsprint fibre (grey, seamless, 512 px): multiplied over each new poster.
  wrinkle.png  wheat-paste wrinkles and bubbles (grey, seamless, 1024 px): multiplied over each new poster.
  voids.png    screen-print ink voids (alpha, seamless, 512 px): punched out of the printed ink.
  shadow.png   a soft round contact shadow (RGBA, 128 px); rshadow.png a soft rounded-rect shadow (RGBA, 256 x 128).

    python3 films/189_ticket_fees_27_percent/make_board.py [--force] [name ...]
"""
import pathlib
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

XL, XR = -2250.0, 2250.0                   # the two columns of fresh posters
WALL_TILE_W, WALL_TILE_H = 4800.0, 7200.0  # world px per wall tile
WALL_TEX_W, WALL_TEX_H = 1920, 2880        # texels per tile (0.4 texel per world px)
COURSE = 144.0                             # brick course height (world px): 50 courses per tile
BRICK = 480.0                              # brick length with its joint: 10 per row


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
    tmp.replace(out)                          # atomic: render workers may call make() at once
    return out


def _wrap_blur(a, r):
    h, w = a.shape
    fy = np.fft.fftfreq(h)[:, None]
    fx = np.fft.fftfreq(w)[None, :]
    g = np.exp(-2 * (np.pi * r) ** 2 * (fx ** 2 + fy ** 2))
    return np.real(np.fft.ifft2(np.fft.fft2(a) * g)).astype(np.float32)


# ------------------------------------------------------------------ the wall
PAPERS = [(232, 222, 196), (226, 214, 190), (238, 232, 222), (214, 204, 186), (196, 92, 80), (70, 96, 140),
          (214, 176, 70), (58, 58, 62), (238, 236, 230), (120, 150, 120), (210, 120, 140), (230, 140, 60)]
INKS = [(170, 60, 58), (46, 60, 96), (30, 30, 34), (196, 120, 40), (60, 110, 100), (150, 70, 120), (90, 90, 96),
        (200, 160, 50), (120, 40, 40), (70, 120, 160), (236, 230, 214)]


def _poster_poly(x0, y0, x1, y1, rng, jag):
    """A rectangle with torn, slightly wavy edges (points every ~12 texels)."""
    pts = []
    for (ax, ay, bx, by) in ((x0, y0, x1, y0), (x1, y0, x1, y1), (x1, y1, x0, y1), (x0, y1, x0, y0)):
        n = max(2, int(np.hypot(bx - ax, by - ay) / 12))
        for i in range(n):
            u = i / n
            px, py = ax + (bx - ax) * u, ay + (by - ay) * u
            nx, ny = (by - ay), -(bx - ax)
            ln = max(1e-6, np.hypot(nx, ny))
            d = rng.normal(0, jag)
            pts.append((px + nx / ln * d, py + ny / ln * d))
    return pts


def _draw_poster(dr, x0, y0, w, h, rng, fade):
    """One old poster: a thin grime line along its lower-right edges, paper, then a design of blocks, discs, bands
    and bars (no letters, no rings or arcs that could read as letters), torn edges."""
    x1, y1 = x0 + w, y0 + h
    paper = np.array(PAPERS[rng.integers(len(PAPERS))], np.float32)
    ink = np.array(INKS[rng.integers(len(INKS))], np.float32)
    ink2 = np.array(INKS[rng.integers(len(INKS))], np.float32)
    if np.abs(ink - paper).sum() < 90:
        ink = np.array((30, 30, 34), np.float32) if paper.mean() > 120 else np.array((236, 230, 214), np.float32)

    def f(c):
        c = np.asarray(c, np.float32)
        return tuple(int(v) for v in c + (np.array((200, 190, 174)) - c) * fade)
    dr.polygon(_poster_poly(x0 + 3, y0 + 4, x1 + 3, y1 + 4, rng, 1.6), fill=(52, 46, 40))
    dr.polygon(_poster_poly(x0, y0, x1, y1, rng, 1.6), fill=f(paper))
    kind = rng.integers(5)
    m = 0.08
    ix0, iy0, ix1, iy1 = x0 + w * m, y0 + h * m, x1 - w * m, y1 - h * m
    if kind == 0:                         # a big disc over a band
        r = min(w, h) * rng.uniform(0.22, 0.32)
        cx, cy = rng.uniform(ix0 + r, ix1 - r), iy0 + r + (iy1 - iy0) * 0.08
        dr.ellipse([cx - r, cy - r, cx + r, cy + r], fill=f(ink))
        by = iy0 + (iy1 - iy0) * 0.72
        dr.rectangle([ix0, by, ix1, by + h * 0.09], fill=f(ink2))
    elif kind == 1:                       # two bold bands
        dr.rectangle([ix0, iy0 + h * 0.05, ix1, iy0 + h * 0.28], fill=f(ink))
        dr.rectangle([ix0, iy1 - h * 0.22, ix1, iy1 - h * 0.06], fill=f(ink2))
    elif kind == 2:                       # a block (a photo panel) and a bar under it
        dr.rectangle([ix0, iy0, ix1, iy0 + (iy1 - iy0) * 0.6], fill=f(ink))
        dr.rectangle([ix0, iy1 - h * 0.15, ix0 + (ix1 - ix0) * rng.uniform(0.5, 0.9), iy1 - h * 0.07], fill=f(ink2))
    elif kind == 3:                       # a diagonal wedge
        dr.polygon([(ix0, iy1), (ix1, iy0 + h * 0.2), (ix1, iy1)], fill=f(ink))
        dr.rectangle([ix0, iy0 + h * 0.04, ix0 + (ix1 - ix0) * 0.7, iy0 + h * 0.12], fill=f(ink2))
    else:                                 # a split field
        dr.rectangle([ix0, iy0, (ix0 + ix1) / 2, iy1], fill=f(ink))
        dr.rectangle([(ix0 + ix1) / 2, iy0 + h * 0.5, ix1, iy1], fill=f(ink2))


def wall():
    H, W = WALL_TEX_H, WALL_TEX_W
    k = W / WALL_TILE_W                        # texels per world px
    rng = np.random.default_rng(189)
    y = np.arange(H, dtype=np.float32)[:, None]
    x = np.arange(W, dtype=np.float32)[None, :]
    # ---- brick: running bond, sooty red, dirty mortar
    ch, bl = COURSE * k, BRICK * k
    row = np.floor(y / ch).astype(int)
    xo = (x + (row % 2) * bl / 2) % W
    col = np.floor(xo / bl).astype(int)
    bid = (row * 37 + col * 101) % 997
    tone = np.random.default_rng(7).uniform(-1, 1, 997).astype(np.float32)[bid]
    soot = np.random.default_rng(8).uniform(0, 1, 997).astype(np.float32)[bid]
    jy, jx = y % ch, xo % bl
    mort = ((jy < 0.15 * ch) | (jx < 0.06 * bl)).astype(np.float32)
    mort = _wrap_blur(mort, 0.6)
    base = np.array((128, 64, 48), np.float32)
    brick = base[None, None, :] * (1 + 0.16 * tone[..., None]) * (1 - 0.35 * (soot[..., None] > 0.7))
    brick *= (1 + 0.08 * pnoise(H, W, 160, 160, 1))[..., None]
    mortar_rgb = np.array((140, 132, 120), np.float32) * (1 + 0.1 * pnoise(H, W, 60, 60, 2))[..., None]
    brick = brick * (1 - mort[..., None]) + mortar_rgb * mort[..., None]
    brick *= (1 - 0.25 * np.clip(pnoise(H, W, 6, 4, 3), 0, None))[..., None]            # soot bloom
    # ---- poster layers (two passes: an old layer, then a newer one torn through to it)
    layers = []
    for p, (n, fade) in enumerate(((90, 0.5), (70, 0.36))):
        im = Image.new("RGB", (W, H), (0, 0, 0))
        msk = Image.new("L", (W, H), 0)
        dr, dm = ImageDraw.Draw(im), ImageDraw.Draw(msk)
        r = np.random.default_rng(300 + p)
        for i in range(n):
            w = r.uniform(1300, 2600) * k
            h = w * r.uniform(1.2, 1.5)
            x0, y0 = r.uniform(0, W), r.uniform(0, H)
            for dx in (-W, 0, W):
                for dy in (-H, 0, H):
                    if x0 + dx > W or x0 + dx + w < 0 or y0 + dy > H or y0 + dy + h < 0:
                        continue
                    rs = np.random.default_rng(10000 * p + i)       # same design at every wrap offset
                    _draw_poster(dr, x0 + dx, y0 + dy, w, h, rs, fade)
                    dm.polygon(_poster_poly(x0 + dx, y0 + dy, x0 + dx + w, y0 + dy + h,
                                            np.random.default_rng(10000 * p + i), 1.6), fill=255)
        layers.append((np.asarray(im, np.float32), np.asarray(msk, np.float32) / 255))
    old, m_old = layers[0]
    new, m_new = layers[1]
    # tears through the newer layer to the old one, and through both to the brick
    tear1 = pnoise(H, W, 3, 9, 20) + 0.3 * pnoise(H, W, 90, 90, 21)
    tear2 = pnoise(H, W, 3, 8, 22) + 0.3 * pnoise(H, W, 90, 90, 23)
    keep_new = m_new * (tear1 < 1.0)
    keep_old = np.maximum(m_old, 0.0) * (tear2 < 1.05)
    cover = np.clip(keep_old + keep_new, 0, 1)
    img = brick.copy()
    ko = keep_old[..., None]
    img = img * (1 - ko) + old * ko
    kn = keep_new[..., None]
    img = img * (1 - kn) + new * kn
    # torn rims: a thin line of white paper fibre where a layer ends over what is beneath
    for mk in (keep_new, keep_old):
        edge = np.abs(_wrap_blur(mk, 1.2) - mk) > 0.18
        rim = _wrap_blur(edge.astype(np.float32), 0.7)[..., None] * mk[..., None]
        img = img * (1 - 0.55 * rim) + np.array((236, 230, 216), np.float32) * 0.55 * rim
    # weathering: sun bleach, water streaks, paste stains, grime
    gray = img.mean(axis=2, keepdims=True)
    warm = np.array((1.03, 1.0, 0.94), np.float32)
    paper_area = cover[..., None]
    img = img * (1 - 0.42 * paper_area) + gray * warm * 0.42 * paper_area          # desaturate the paper
    streak = np.clip(pnoise(H, W, 3, 120, 30), 0, None) * np.clip(pnoise(H, W, 2, 30, 31) + 0.4, 0, 1)
    img *= (1 - 0.10 * streak)[..., None]
    paste = np.clip(pnoise(H, W, 10, 10, 32) - 1.0, 0, None)
    img = img * (1 - 0.15 * paste[..., None]) + np.array((186, 160, 110), np.float32) * 0.15 * paste[..., None]
    grime = pnoise(H, W, 5, 7, 33)
    img *= (1 + 0.07 * grime)[..., None]
    fib = pnoise(H, W, 400, 400, 34)
    img *= (1 + 0.035 * fib * cover)[..., None]
    img *= 0.78                                  # old paper sits darker than the fresh posters
    _save(np.clip(img, 0, 255).astype(np.uint8), "wall.png", "RGB")
    # the wall without posters, for the brick patch behind the caption band (same tile)
    return _save(np.clip(brick * 0.86, 0, 255).astype(np.uint8), "brick.png", "RGB")


def paper(n=512):
    a = 0.965 + 0.02 * pnoise(n, n, 160, 160, 40) + 0.012 * pnoise(n, n, 40, 8, 41) + 0.01 * pnoise(n, n, 12, 12, 42)
    return _save(np.stack([(np.clip(a, 0, 1) * 255).astype(np.uint8)] * 3, -1), "paper.png", "RGB")


def wrinkle(n=1024):
    """Wheat-paste wrinkles: long soft ridges (mostly vertical, from the brush) and a few bubbles."""
    rid = pnoise(n, n, 60, 6, 50)
    ridge = np.abs(rid)
    a = 1.0 - 0.05 * np.exp(-(ridge / 0.08) ** 2) + 0.02 * np.exp(-((ridge - 0.25) / 0.1) ** 2)
    bub = pnoise(n, n, 9, 9, 51)
    a *= 1 - 0.03 * np.clip(bub - 1.4, 0, None)
    a *= 1 + 0.012 * pnoise(n, n, 200, 200, 52)
    return _save(np.stack([(np.clip(a, 0, 1) * 255).astype(np.uint8)] * 3, -1), "wrinkle.png", "RGB")


def voids(n=512):
    """Screen-print voids: tiny specks where the ink did not take (alpha = how much ink is missing)."""
    sp = pnoise(n, n, 180, 180, 60)
    a = np.clip((sp - 2.2) * 1.4, 0, 1) * 0.85 + np.clip(pnoise(n, n, 30, 30, 61) - 2.4, 0, 1) * 0.3
    img = np.zeros((n, n, 4), np.uint8)
    img[..., :3] = 255
    img[..., 3] = (np.clip(a, 0, 1) * 255).astype(np.uint8)
    return _save(img, "voids.png", "RGBA")


def shadow(n=128):
    y, x = np.mgrid[0:n, 0:n].astype(np.float32)
    r = np.hypot(x - n / 2 + 0.5, y - n / 2 + 0.5) / (n / 2)
    a = np.clip(1 - r, 0, 1) ** 2.2
    img = np.zeros((n, n, 4), np.uint8)
    img[..., 3] = (a * 255).astype(np.uint8)
    return _save(img, "shadow.png", "RGBA")


def rshadow(w=256, h=128):
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).rounded_rectangle([w * 0.12, h * 0.2, w * 0.88, h * 0.8], radius=h * 0.1, fill=255)
    m = m.filter(ImageFilter.GaussianBlur(h * 0.12))
    img = np.zeros((h, w, 4), np.uint8)
    img[..., 3] = np.asarray(m)
    return _save(img, "rshadow.png", "RGBA")


MAKERS = dict(wall=wall, paper=paper, wrinkle=wrinkle, voids=voids, shadow=shadow, rshadow=rshadow)
FILES = dict(wall="brick.png")


def make(force=False, names=None):
    for name, fn in MAKERS.items():
        if names and name not in names:
            continue
        if force or not (PREP / FILES.get(name, f"{name}.png")).exists():
            fn()


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    make("--force" in sys.argv, args or None)
    print("textures in", PREP)
