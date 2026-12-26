"""The textures and sprites of this film: THE SALEROOM AFTER HOURS. scene.py draws the frames, the bid board, the
paddles, the gavel, the leaf panels and every word; this file makes the surfaces (all tiled or placed with
drawImageRect, never an image shader).

Writes (once; --force redoes it) into assets/prep/:
  wall.png      the saleroom wall (RGB, seamless): oxblood silk damask, a glossy satin medallion-and-scroll motif on a
                matte ribbed ground, in a half-drop repeat (2 x 2 motifs a tile). 1024 px = WALL_W world px.
  paper.png     ivory laid paper (RGB, seamless): fine laid lines, chain lines, fibres. 512 px = PAPER_W world px.
  wood.png      polished mahogany (RGB, seamless): long red-brown grain with darker figure. 512 px = WOOD_W world px.
  brushed.png   brushed metal (grey, RGB, seamless), tinted brass or gold in scene.py. 512 px = BRUSH_W world px.
  leaf.png      ONE sheet of gold leaf (RGBA, 256 px): crinkled, bright and dark facets, a slightly ragged edge.

    python3 films/137_yahoo_44_billion_no/make_board.py [--force] [name ...]
"""
import math
import pathlib
import sys

import numpy as np
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

WALL_W = 2400.0                 # world px per wall tile (a damask motif is 1200 world px)
PAPER_W = 1400.0
WOOD_W = 1600.0
BRUSH_W = 1500.0


def pnoise(h, w, sy, sx, seed):
    """Periodic (tileable) noise, unit std: sy / sx = cut-off in cycles across the tile."""
    rng = np.random.default_rng(seed)
    n = rng.standard_normal((h, w))
    fy = np.fft.fftfreq(h)[:, None] * h / sy
    fx = np.fft.fftfreq(w)[None, :] * w / sx
    out = np.real(np.fft.ifft2(np.fft.fft2(n) * np.exp(-(fx ** 2 + fy ** 2))))
    return ((out - out.mean()) / (out.std() + 1e-9)).astype(np.float32)


def _save(img, name, mode="RGB"):
    PREP.mkdir(parents=True, exist_ok=True)
    out = PREP / name
    tmp = out.with_suffix(".tmp.png")
    Image.fromarray(img, mode).save(tmp)
    tmp.replace(out)                                   # atomic: render workers may call make() at once
    return out


def sstep(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


# ------------------------------------------------------------------ the damask wall
def motif(u, v):
    """Damask motif (0..1) in local coords u, v in -1..1 (mirror-symmetric in u): a scalloped medallion, a lozenge
    frame of thin scrolls, a crown of leaves above and a pendant below."""
    au = np.abs(u)
    r = np.sqrt(u * u + v * v) + 1e-6
    th = np.arctan2(v, u)
    out = np.zeros_like(u)
    # the medallion: a rosette with eight scalloped petals and a ring
    rr = 0.30 * (1 + 0.16 * np.cos(8 * th))
    out = np.maximum(out, 1 - sstep(rr - 0.015, rr + 0.015, r))
    out = np.where((r > 0.09) & (r < 0.13), 0.0, out)                      # a thin matte ring inside it
    out = np.maximum(out, 1 - sstep(0.035, 0.05, np.abs(r - 0.38)))        # an outer ring
    # the lozenge of scrolls: |u|/0.62 + |v|/0.9 = 1, a thin band with small curls at the corners
    d = au / 0.66 + np.abs(v) / 0.92
    out = np.maximum(out, 1 - sstep(0.018, 0.034, np.abs(d - 1.0)))
    for cy in (-0.92, 0.92):
        rc = np.sqrt(au ** 2 + (v - cy) ** 2)
        out = np.maximum(out, 1 - sstep(0.07, 0.09, rc))
    rc = np.sqrt((au - 0.66) ** 2 + v ** 2)
    out = np.maximum(out, 1 - sstep(0.06, 0.08, rc))
    # leaves: three lobes above and below the medallion
    for cy, sgn in ((-0.62, -1), (0.62, 1)):
        for cx, k in ((0.0, 1.0), (0.17, 0.75)):
            ex = (au - cx) / (0.07 * k)
            ey = (v - cy + sgn * 0.02 * (cx > 0)) / (0.16 * k)
            out = np.maximum(out, 1 - sstep(0.85, 1.0, np.sqrt(ex * ex + ey * ey)))
    # little dots in the lattice gaps
    for cx, cy in ((0.0, 1.0), (1.0, 0.0), (1.0, 1.0), (0.0, -1.0), (1.0, -1.0)):
        rc = np.sqrt((au - cx) ** 2 + (v - cy) ** 2)
        out = np.maximum(out, 1 - sstep(0.045, 0.06, rc))
    return np.clip(out, 0, 1)


def make_wall(n=1024, seed=5):
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    cell = n / 2.0
    # half-drop repeat: odd columns of motifs are shifted down half a cell
    colx = np.floor(xx / cell)
    yoff = np.where(colx % 2 == 1, cell / 2, 0.0)
    u = ((xx % cell) / cell) * 2 - 1
    v = (((yy + yoff) % cell) / cell) * 2 - 1
    m = motif(u, v)
    m = np.clip(m + 0.06 * pnoise(n, n, 60, 60, seed) * m, 0, 1)
    # silk: a matte ground ribbed horizontally, the satin motif ribbed vertically and glossier
    rib_h = 0.5 + 0.5 * np.sin(yy * 2 * math.pi / 3.0)
    rib_v = 0.5 + 0.5 * np.sin(xx * 2 * math.pi / 2.6)
    slub = 0.04 * pnoise(n, n, n / 1.5, 6, seed + 1)                       # slubs in the weft
    sheen = 0.07 * pnoise(n, n, 2, 2, seed + 2) + 0.04 * pnoise(n, n, 5, 5, seed + 3)
    ground = 0.80 + 0.05 * rib_h + slub + sheen
    satin = 1.12 + 0.05 * rib_v + 0.6 * slub + 1.6 * sheen
    k = ground * (1 - m) + satin * m
    # oxblood: deep red with a touch of brown
    r = 0.255 * k
    g = 0.052 * k
    b = 0.068 * k
    rgb = np.stack([r, g, b], -1)
    return _save((np.clip(rgb, 0, 1) * 255).astype(np.uint8), "wall.png")


# ------------------------------------------------------------------ ivory laid paper
def make_paper(n=512, seed=11):
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    v = 0.93 + 0.018 * pnoise(n, n, 4, 4, seed) + 0.012 * pnoise(n, n, 40, 40, seed + 1)
    v += 0.010 * np.sin(yy * 2 * math.pi / 4.0)                            # laid lines
    v -= 0.020 * (1 - sstep(0.0, 2.0, np.abs((xx % 128) - 64)))            # chain lines
    fib = np.clip(pnoise(n, n, 140, 8, seed + 2) - 2.2, 0, None) * 0.05
    v -= fib
    rgb = np.stack([v * 1.0, v * 0.965, v * 0.885], -1)
    return _save((np.clip(rgb, 0, 1) * 255).astype(np.uint8), "paper.png")


# ------------------------------------------------------------------ mahogany
def make_wood(n=512, seed=31):
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    warp = 1.2 * pnoise(n, n, 1.0, 2.0, seed)
    rings = np.sin(yy * 2 * math.pi / 16.0 + warp * 3.0 + 0.8 * pnoise(n, n, 4, 1.0, seed + 1))
    grain = 0.07 * rings + 0.07 * pnoise(n, n, 120, 1.0, seed + 2) + 0.04 * pnoise(n, n, 3, 3, seed + 3)
    pores = np.clip(pnoise(n, n, 200, 4, seed + 4) - 1.8, 0, None) * 0.10
    v = 0.55 + grain - pores
    rgb = np.stack([v * 0.50, v * 0.20, v * 0.12], -1)
    return _save((np.clip(rgb, 0, 1) * 255).astype(np.uint8), "wood.png")


# ------------------------------------------------------------------ brushed metal
def make_brushed(n=512, seed=51):
    v = 0.78 + 0.07 * pnoise(n, n, 200, 1.0, seed) + 0.04 * pnoise(n, n, 60, 0.6, seed + 1) \
        + 0.03 * pnoise(n, n, 3, 3, seed + 2)
    rgb = np.stack([v, v, v], -1)
    return _save((np.clip(rgb, 0, 1) * 255).astype(np.uint8), "brushed.png")


# ------------------------------------------------------------------ one sheet of gold leaf
def make_leaf(n=256, seed=71):
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    # crinkle: a height field of a few creases; light from the upper left
    hgt = 1.0 * pnoise(n, n, 5, 5, seed) + 0.5 * pnoise(n, n, 12, 12, seed + 1)
    for k in range(5):
        rng = np.random.default_rng(seed + 10 + k)
        a, c = rng.uniform(0, math.pi), rng.uniform(0.2, 0.8) * n
        d = (xx * math.cos(a) + yy * math.sin(a)) - c
        hgt += 0.9 * np.exp(-(d / rng.uniform(1.5, 3.5)) ** 2) * rng.choice([-1, 1])
    gy, gx = np.gradient(hgt)
    lam = np.clip(0.86 - 0.5 * gx - 0.5 * gy, 0.3, 1.5)
    spec = np.clip(-gx - gy - 0.6, 0, None) ** 1.5 * 0.9
    base = np.stack([1.00 * lam + spec, 0.80 * lam + spec * 0.95, 0.40 * lam + spec * 0.7], -1)
    # a ragged edge: a soft square mask with noisy borders
    e = 4.0 + 2.5 * pnoise(n, n, 30, 30, seed + 3)
    dist = np.minimum.reduce([xx, yy, n - 1 - xx, n - 1 - yy])
    alpha = sstep(0.0, 1.0, (dist - e) / 3.0)
    rgba = np.concatenate([np.clip(base, 0, 1), alpha[..., None]], -1)
    return _save((rgba * 255).astype(np.uint8), "leaf.png", "RGBA")


def make(force=False, only=()):
    jobs = {"wall.png": make_wall, "paper.png": make_paper, "wood.png": make_wood, "brushed.png": make_brushed,
            "leaf.png": make_leaf}
    for name, fn in jobs.items():
        if only and name.split(".")[0] not in only:
            continue
        if force or not (PREP / name).exists():
            fn()


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    make(force="--force" in sys.argv, only=tuple(args))
    print("assets/prep:", sorted(p.name for p in PREP.glob("*.png")))
