"""The board of this film: THE HONEY HOUSE WALL. Vertical cedar boards, charred the Japanese way (yakisugi): the
surface burnt to a deep black crust that has cracked into small raised blocks, the "alligator" char, each block with a
faint warm sheen where the lamp catches it, the cracks between them darker still; the boards meet at thin dark seams,
and here and there the crust is rubbed thin and the brown grain shows through. It is dark enough that the burned
captions read on it anywhere. Everything on it (the pine hive frames and their comb, the brass hooks, the stencilled
lettering, the grease-pencil notes, the kraft tags, the photo print) is drawn by scene.py.

Writes (once; --force redoes it) a seamless 2048 px tile (5120 world px: scene.py's CharBoard draws it at full size):
  assets/prep/charwood.png

    python3 films/108_side_income/make_board.py [--force]
"""
import pathlib
import sys

import numpy as np
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"
SKILL = HERE.parents[1] / ".claude" / "skills" / "cinematic-film" / "scripts"
CHAR = np.array([20, 17, 15], np.float32)            # the burnt crust
SHEEN = np.array([78, 70, 64], np.float32)           # where a block's top catches the lamp
CRACK = np.array([4, 3, 3], np.float32)              # the cracks between blocks
GRAIN = np.array([62, 40, 24], np.float32)           # cedar grain where the crust is rubbed thin
SEAM = np.array([2, 2, 2], np.float32)


def _noise(size, scale, seed):
    sys.path.insert(0, str(SKILL))
    from prep_assets import tile_noise
    return tile_noise(size, scale, seed)


def _aniso(size, scale, seed, stretch=6.0):
    """Tileable noise stretched vertically (the grain of an upright board)."""
    rng = np.random.default_rng(seed)
    n = rng.standard_normal((size, size))
    fy = np.fft.fftfreq(size)[:, None] * size
    fx = np.fft.fftfreq(size)[None, :] * size
    f = np.sqrt(fx ** 2 + (fy * stretch) ** 2) / scale
    out = np.real(np.fft.ifft2(np.fft.fft2(n) * np.exp(-f ** 2)))
    return (out - out.mean()) / (out.std() + 1e-9)


def _save(img, name):
    PREP.mkdir(parents=True, exist_ok=True)
    out = PREP / name
    tmp = out.with_suffix(".tmp.png")
    Image.fromarray(img).save(tmp)
    tmp.replace(out)                                 # atomic: render workers may call make() at once
    return out


def _voronoi(size, nx, ny, seed, jitter=0.85):
    """Periodic jittered-grid Voronoi: (F1, F2, id of the nearest site, dx, dy to it). Cells nx x ny over the tile."""
    rng = np.random.default_rng(seed)
    cw, ch = size / nx, size / ny
    jx = 0.5 + jitter * (rng.random((ny, nx)) - 0.5)
    jy = 0.5 + jitter * (rng.random((ny, nx)) - 0.5)
    yy, xx = np.mgrid[0:size, 0:size].astype(np.float32)
    ci, cj = np.floor(xx / cw).astype(int), np.floor(yy / ch).astype(int)
    f1 = np.full((size, size), 1e9, np.float32)
    f2 = np.full((size, size), 1e9, np.float32)
    idx = np.zeros((size, size), np.int64)
    ddx = np.zeros((size, size), np.float32)
    ddy = np.zeros((size, size), np.float32)
    for dj in (-1, 0, 1):
        for di in (-1, 0, 1):
            i, j = ci + di, cj + dj
            im, jm = i % nx, j % ny
            px = (i + jx[jm, im]) * cw
            py = (j + jy[jm, im]) * ch
            dx, dy = (xx - px) / cw, (yy - py) / ch
            d = np.sqrt(dx * dx + dy * dy)
            closer = d < f1
            f2 = np.where(closer, f1, np.minimum(f2, d))
            f1 = np.where(closer, d, f1)
            idx = np.where(closer, jm * nx + im, idx)
            ddx = np.where(closer, dx, ddx)
            ddy = np.where(closer, dy, ddy)
    return f1, f2, idx, ddx, ddy


def _strips(size, lo, hi, rng):
    """Positions 0 = p0 < p1 < ... < pn = size with random spacings in [lo, hi] (scaled to fit the tile)."""
    gaps = []
    while sum(gaps) < size:
        gaps.append(rng.uniform(lo, hi))
    gaps = np.array(gaps) * size / sum(gaps)
    return np.concatenate([[0.0], np.cumsum(gaps)])


def make_wall(size=2048):
    rng = np.random.default_rng(108)
    yy, xx = np.mgrid[0:size, 0:size].astype(np.float32)
    # the alligator crust: long wavy cracks ALONG the grain cut into strips, and every strip broken into blocks by
    # short cross-cracks at random spacings (scales a little taller than wide, as on a charred board)
    wx = 3.5 * _aniso(size, 40, 21, stretch=3.0) + 1.5 * _noise(size, 120, 22)
    xs = _strips(size, 12.0, 25.0, rng)
    xw = (xx + wx) % size
    s = np.clip(np.searchsorted(xs, xw, side="right") - 1, 0, len(xs) - 2)
    left, right = xs[s], xs[s + 1]
    dv = np.minimum(xw - left, right - xw)                       # px to the nearest crack along the grain
    u = (xw - left) / (right - left)
    ns = len(xs) - 1
    tabd = np.zeros((ns, size), np.float32)                      # per strip: px to the nearest cross-crack
    tabk = np.zeros((ns, size), np.int64)                        # per strip: block number
    tabv = np.zeros((ns, size), np.float32)                      # per strip: 0..1 down the block
    ys_all = []
    for k in range(ns):
        ys = _strips(size, 13.0, 34.0, rng) + rng.uniform(0, size)
        ys = np.sort(ys % size)
        ys = np.concatenate([[ys[-1] - size], ys, [ys[0] + size]])
        y = np.arange(size)
        j = np.clip(np.searchsorted(ys, y, side="right") - 1, 0, len(ys) - 2)
        top, bot = ys[j], ys[j + 1]
        tabd[k] = np.minimum(y - top, bot - y)
        tabk[k] = (j % (len(ys) - 2)) + 1000 * k
        tabv[k] = (y - top) / (bot - top)
        ys_all.append(len(ys))
    wy = 1.5 * _noise(size, 60, 23)
    slant = 3.0 * (rng.random(ns) - 0.5)
    yw = (yy + wy + slant[s] * (u - 0.5) * 6).astype(int) % size
    dh = tabd[s, yw]
    vv = tabv[s, yw]
    bid = tabk[s, yw]
    keep = rng.random(1000 * ns + 1000) < 0.82                    # some cross-cracks are missing: longer blocks
    dh = np.where(keep[bid % (1000 * ns + 1000)], dh, 9.0)
    cell_v = rng.random(1000 * ns + 1000).astype(np.float32)
    v = cell_v[bid % (1000 * ns + 1000)]
    wv = 1.15 + 0.5 * _noise(size, 200, 24)                       # crack width wanders
    wh = 0.95 + 0.45 * _noise(size, 200, 25)
    crack = np.maximum(np.clip(1 - dv / np.clip(wv, 0.5, None), 0, 1), np.clip(1 - dh / np.clip(wh, 0.4, None), 0, 1))
    crack = crack ** 0.8
    # each block is domed and glossy: lit from the upper left, darker toward its lower edge
    dome = np.clip(1 - ((u - 0.42) ** 2 / 0.22 + (vv - 0.38) ** 2 / 0.30), 0, 1)
    lit = dome ** 1.6 * (0.35 + 0.65 * v ** 1.8)
    rim = np.clip(1 - np.minimum(dv, dh) / 2.6, 0, 1) * (vv < 0.5) * (u < 0.6)
    img = CHAR[None, None, :] * (0.70 + 0.5 * v[..., None])
    img = img + (SHEEN - CHAR)[None, None, :] * (0.62 * lit + 0.18 * rim)[..., None]
    img *= (1 - 0.18 * np.clip(vv - 0.65, 0, 1) / 0.35)[..., None]
    img = img * (1 - crack[..., None]) + CRACK[None, None, :] * crack[..., None]
    # rubbed-thin patches where the brown cedar grain shows (soft, rare)
    grain = 0.5 + 0.5 * _aniso(size, 260, 7, stretch=9.0)
    rub = np.clip(_noise(size, 3, 8) * 0.9 - 0.8, 0, 1) ** 1.2 * (1 - crack)
    img = img * (1 - 0.4 * rub[..., None]) + GRAIN[None, None, :] * (0.4 * rub * (0.5 + 0.7 * grain))[..., None]
    # the boards: 8 upright boards per tile, each a slightly different burn, thin dark seams with a lit lip
    nb = 8
    bw = size / nb
    x1 = np.arange(size, dtype=np.float32)
    board = np.floor(x1 / bw).astype(int)
    tone = 0.88 + 0.24 * rng.random(nb).astype(np.float32)
    img *= tone[board][None, :, None]
    img *= (1 + 0.07 * _aniso(size, 18, 11, stretch=8.0))[..., None]
    pos = x1 - board * bw
    seam = np.clip(1 - np.minimum(pos, bw - pos) / 3.4, 0, 1) ** 1.4
    lip = np.clip(1 - np.abs(pos - 5.5) / 2.5, 0, 1)
    img = img * (1 - seam[None, :, None]) + SEAM[None, None, :] * seam[None, :, None]
    img += np.array([24, 20, 18], np.float32)[None, None, :] * lip[None, :, None]
    # grit
    img *= (1 + 0.04 * _noise(size, 500, 31))[..., None]
    sp = rng.random((size, size))
    img[sp > 0.9993] *= 1.8
    return _save(img.clip(0, 255).astype(np.uint8), "charwood.png")


def make(force=False):
    p = PREP / "charwood.png"
    return [p if (p.exists() and not force) else make_wall()]


if __name__ == "__main__":
    for p in make(force="--force" in sys.argv):
        print(p)
