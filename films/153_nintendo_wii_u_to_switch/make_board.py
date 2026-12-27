"""The textures of this film: THE ARCADE SCREEN AFTER HOURS. scene.py draws the stars, the window frames, the pixel
type, the blocks, the TV, the pads and every word; this file makes the surfaces (tiled with drawImageRect, never an
image shader).

Writes (once; --force redoes it) into assets/prep/:
  grid.png    the screen itself (RGB, seamless): a deep blue-black pixel matrix, 16 x 16 cells, each cell a touch
              brighter in its middle than at its edges, the cells a little uneven (phosphor), very low contrast so
              it never reads as a pattern behind the type. 1024 px = GRID_W world px (one cell = GRID_W / 16).
  glass.png   the dark glass inside a window frame (RGB, seamless): 16 x 16 finer cells, a faint blue sheen.
              1024 px = GLASS_W world px.

    python3 films/153_nintendo_wii_u_to_switch/make_board.py [--force] [name ...]
"""
import pathlib
import sys

import numpy as np
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

GRID_W = 1280.0                 # 16 cells of 80 world px
GRID_CELL = GRID_W / 16
GLASS_W = 640.0                 # 16 cells of 40 world px (n / k must be whole: 1024 / 16)
BG = (6, 7, 19)                 # the screen between the cells (scene.py uses the same)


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


def _cells(n, k, base, mid, edge, seed, var, sheen=0.0):
    """k x k cells over an n px seamless texture: per-cell tone, brighter middles, dark seams."""
    rng = np.random.default_rng(seed)
    c = n // k
    assert c * k == n, (n, k)
    yy, xx = np.mgrid[0:c, 0:c].astype(np.float32)
    u = (xx + 0.5) / c * 2 - 1
    v = (yy + 0.5) / c * 2 - 1
    r = np.maximum(np.abs(u), np.abs(v))                       # square falloff: an LED cell
    prof = np.clip(1 - r ** 6, 0, 1)[..., None]                # flat middle, dark rim
    seam = (r > 0.93)[..., None]
    img = np.zeros((n, n, 3), np.float32)
    big = pnoise(n, n, 3.0, 3.0, seed + 7)[..., None]          # slow phosphor unevenness
    for i in range(k):
        for j in range(k):
            t = 1 + var * rng.standard_normal()
            cell = np.array(edge, np.float32) + (np.array(mid, np.float32) - np.array(edge, np.float32)) * prof * t
            cell = np.where(seam, np.array(base, np.float32), cell)
            img[i * c:(i + 1) * c, j * c:(j + 1) * c] = cell
    img *= 1 + 0.06 * big
    if sheen:
        img += sheen * (pnoise(n, n, 2.0, 2.0, seed + 11)[..., None] * np.array([0.4, 0.7, 1.0], np.float32))
    img = np.roll(img, (c // 2, c // 2), axis=(0, 1))          # tile edges through cell middles: no dark seam
    return np.clip(img, 0, 255).astype(np.uint8)


def grid(n=1024):
    return _save(_cells(n, 16, BG, (11, 13, 31), (8, 9, 24), 3, 0.10), "grid.png", "RGB")


def glass(n=1024):
    return _save(_cells(n, 16, (5, 7, 18), (14, 18, 40), (10, 12, 30), 5, 0.08, sheen=1.2), "glass.png", "RGB")


MAKERS = {"grid.png": grid, "glass.png": glass}


def make(force=False, names=None):
    for name, fn in MAKERS.items():
        if names and name not in names:
            continue
        if force or not (PREP / name).exists():
            fn()


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    make("--force" in sys.argv, [a if a.endswith(".png") else a + ".png" for a in args] or None)
    print("textures in", PREP)
