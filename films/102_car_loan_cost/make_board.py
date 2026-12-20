"""The board of this film: A CAR'S DASHBOARD AT NIGHT, seen from the driver's seat with the camera hanging over it.
Black soft-touch vinyl with a fine pebbled leather grain (lit from the top left, so every pebble has a soft highlight
and a shadow), a faint large-scale sheen and a few wipe marks. Everything else on it is drawn by scene.py and belongs
to a dashboard: stitched panel seams, instrument pods with chrome rings, gauges, an odometer, trip-computer screens,
console buttons and warning lamps.

Writes assets/prep/vinyl.png (once; --force redoes it): a seamless 1024 px tile (2458 world px at the engine's tile).

    python3 films/102_car_loan_cost/make_board.py [--force]
"""
import pathlib
import sys

import numpy as np
from PIL import Image, ImageFilter

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"
SKILL = HERE.parents[1] / ".claude" / "skills" / "cinematic-film" / "scripts"
BASE = np.array([25, 25, 27], np.float32)          # black vinyl under a dim cabin light


def _noise(size, scale, seed):
    sys.path.insert(0, str(SKILL))
    from prep_assets import tile_noise
    return tile_noise(size, scale, seed)


def _wrap_blur(a, r):
    n0, n1 = a.shape
    big = np.tile(a, (3, 3))
    lo, hi = float(big.min()), float(big.max())
    u8 = ((big - lo) / max(1e-6, hi - lo) * 255).astype(np.uint8)
    b = np.asarray(Image.fromarray(u8).filter(ImageFilter.GaussianBlur(r)), np.float32) / 255 * (hi - lo) + lo
    return b[n0:2 * n0, n1:2 * n1]


def _save(img, name):
    PREP.mkdir(parents=True, exist_ok=True)
    out = PREP / name
    tmp = out.with_suffix(".tmp.png")
    Image.fromarray(img).save(tmp)
    tmp.replace(out)                                 # atomic: render workers may call make() at once
    return out


def make_vinyl(size=1024):
    rng = np.random.default_rng(102)
    # pebbles: a cellular height field (distance to the nearest of many random seeds, wrapped), softened
    n = 9000
    pts = rng.uniform(0, size, (n, 2)).astype(np.float32)
    cell = 12                                         # bucket grid for a fast nearest-seed search
    g = size // cell
    buckets = [[[] for _ in range(g)] for _ in range(g)]
    for k, (x, y) in enumerate(pts):
        buckets[int(y) // cell % g][int(x) // cell % g].append(k)
    yy, xx = np.mgrid[0:size, 0:size].astype(np.float32)
    d1 = np.full((size, size), 1e9, np.float32)
    for by in range(g):
        for bx in range(g):
            ids = []
            for dy in (-1, 0, 1):
                for dx in (-1, 0, 1):
                    ids += buckets[(by + dy) % g][(bx + dx) % g]
            if not ids:
                continue
            ys, xs = slice(by * cell, (by + 1) * cell), slice(bx * cell, (bx + 1) * cell)
            px, py = xx[ys, xs], yy[ys, xs]
            best = d1[ys, xs]
            for k in ids:
                sx, sy = pts[k]
                ddx = (px - sx + size / 2) % size - size / 2
                ddy = (py - sy + size / 2) % size - size / 2
                best = np.minimum(best, ddx * ddx + ddy * ddy)
            d1[ys, xs] = best
    h = -np.sqrt(d1)                                  # domes: high in each cell's middle, creased at the edges
    h = (h - h.mean()) / (h.std() + 1e-6)
    h = _wrap_blur(h, 0.7)
    h += 0.35 * _noise(size, 160, 5)                  # irregular pebbles, not a honeycomb
    # light from the top left: brighten slopes facing it, darken the others (relief)
    relief = h - np.roll(np.roll(h, 1, 0), 1, 1)
    relief = relief / (np.abs(relief).std() + 1e-6)
    v = 0.085 * np.clip(relief, -2.5, 2.5)
    v += 0.05 * _noise(size, 3, 11) + 0.025 * _noise(size, 9, 12)   # faint large sheen variation
    img = BASE[None, None, :] * (1 + v[..., None])
    # a few soft wipe marks (very faint, cooler)
    wipe = np.zeros((size, size), np.float32)
    for _ in range(7):
        cx, cy = rng.uniform(0, size, 2)
        a0 = rng.uniform(0, np.pi)
        L = rng.uniform(120, 300)
        for s in np.linspace(-0.5, 0.5, 160):
            x, y = int(cx + s * L * np.cos(a0)) % size, int(cy + s * L * np.sin(a0)) % size
            wipe[y, x] += 1
    wipe = _wrap_blur(wipe, 9)
    wipe = wipe / max(1e-6, wipe.max())
    img += (6 * wipe)[..., None] * np.array([0.95, 1.0, 1.08])
    return _save(img.clip(0, 255).astype(np.uint8), "vinyl.png")


def make(force=False):
    p = PREP / "vinyl.png"
    return [p if (p.exists() and not force) else make_vinyl()]


if __name__ == "__main__":
    for p in make(force="--force" in sys.argv):
        print(p)
