"""The textures of this film: THE CARD CATALOGUE AFTER HOURS. scene.py draws the drawers, cards, slips, stamps and
every typed word; this file makes the surfaces (all tiled or placed with drawImageRect, never an image shader).

Writes (once; --force redoes it) into assets/prep/:
  walnut.png  the reading-room table (RGB, seamless): dark walnut, long grain running down the board (y), soft
              figure, fine pores, a few darker streaks, waxed. 1024 px = WALNUT_W world px.
  oak.png     the catalogue drawers (RGB, seamless): quarter-sawn honey oak, grain along x, ray flecks.
              1024 px = OAK_W world px.
  fibre.png   paper fibre for the cards and slips (RGBA, seamless): light and dark specks and fibres, alpha only
              where they are; drawn over the paper colour. 1024 px = FIBRE_W world px.
  ink.png     rubber-stamp wear (RGBA, seamless, alpha = where ink did NOT take): used with kDstOut over a stamp.
              1024 px = INK_W world px.

    python3 films/149_degree_earnings_774/make_board.py [--force] [name ...]
"""
import math
import pathlib
import sys

import numpy as np
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

WALNUT_W = 3600.0
OAK_W = 1500.0
FIBRE_W = 1400.0
INK_W = 900.0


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


def walnut(n=1024):
    # grain: a warped coordinate across x, many thin lines; the warp is low-frequency noise (figure)
    xx = np.arange(n, dtype=np.float32)[None, :].repeat(n, 0)
    warp = 9.0 * pnoise(n, n, 1.2, 2.0, 2) + 3.0 * pnoise(n, n, 3.0, 5.0, 3)
    u = (xx + warp) / n * 2 * math.pi
    lines = np.zeros((n, n), np.float32)
    rng = np.random.default_rng(4)
    for k in (23, 37, 61, 97, 151):                  # integer cycles across the tile: seamless in x
        ph = rng.uniform(0, 2 * math.pi)
        lines += np.sin(k * u + ph + 0.8 * pnoise(n, n, 2.0, 3.0, 10 + k)) / (k ** 0.35)
    lines = lines / np.abs(lines).max()
    fine = pnoise(n, n, 18.0, 300.0, 5)              # pores: short streaks along y
    streak = pnoise(n, n, 1.2, 14.0, 6)               # a few darker streaks down the board
    cloud = pnoise(n, n, 2.0, 2.0, 7)
    v = 0.50 + 0.17 * lines + 0.035 * fine + 0.08 * np.clip(streak, -2, 0) + 0.05 * cloud
    v = np.clip(v, 0.0, 1.0)
    dark = np.array([24, 14, 9], np.float32)
    mid = np.array([58, 36, 23], np.float32)
    light = np.array([96, 64, 40], np.float32)
    rgb = np.where(v[..., None] < 0.5, dark + (mid - dark) * (v[..., None] / 0.5),
                   mid + (light - mid) * ((v[..., None] - 0.5) / 0.5))
    return _save(np.clip(rgb, 0, 255).astype(np.uint8), "walnut.png", "RGB")


def oak(n=1024):
    yy = np.arange(n, dtype=np.float32)[:, None].repeat(n, 1)
    warp = 14.0 * pnoise(n, n, 2.5, 1.5, 12)
    u = (yy + warp) / n * 2 * math.pi
    lines = np.zeros((n, n), np.float32)
    rng = np.random.default_rng(13)
    for k in (31, 53, 89, 131):
        lines += np.sin(k * u + rng.uniform(0, 6.28) + 0.6 * pnoise(n, n, 3.0, 2.0, 20 + k)) / (k ** 0.3)
    lines /= np.abs(lines).max()
    rays = np.clip(pnoise(n, n, 60.0, 9.0, 14) - 1.6, 0, None)      # quarter-sawn ray flecks (short, across)
    pores = pnoise(n, n, 260.0, 20.0, 15)
    v = 0.55 + 0.16 * lines + 0.10 * rays + 0.03 * pores + 0.04 * pnoise(n, n, 2.0, 2.0, 16)
    v = np.clip(v, 0, 1)
    dark = np.array([96, 60, 28], np.float32)
    mid = np.array([156, 108, 58], np.float32)
    light = np.array([206, 160, 102], np.float32)
    rgb = np.where(v[..., None] < 0.55, dark + (mid - dark) * (v[..., None] / 0.55),
                   mid + (light - mid) * ((v[..., None] - 0.55) / 0.45))
    return _save(np.clip(rgb, 0, 255).astype(np.uint8), "oak.png", "RGB")


def fibre(n=1024):
    rng = np.random.default_rng(31)
    a = np.zeros((n, n), np.float32)
    light = np.zeros((n, n), np.float32)
    # short fibres
    for _ in range(2600):
        x, y = rng.uniform(0, n, 2)
        ang = rng.uniform(0, math.pi)
        ln = rng.uniform(4, 22)
        k = rng.uniform(0.15, 0.5)
        for s in np.linspace(-ln / 2, ln / 2, int(ln * 1.5) + 2):
            xi, yi = int(x + s * math.cos(ang)) % n, int(y + s * math.sin(ang)) % n
            if rng.random() < 0.5:
                a[yi, xi] = max(a[yi, xi], k)
            else:
                light[yi, xi] = max(light[yi, xi], k)
    # specks
    for _ in range(1800):
        x, y = rng.integers(0, n, 2)
        a[y, x] = max(a[y, x], rng.uniform(0.2, 0.7))
    cloud = np.clip(0.025 + 0.02 * pnoise(n, n, 6.0, 6.0, 32), 0, 1)       # the paper's cloudy formation
    img = np.zeros((n, n, 4), np.uint8)
    dark_mask = np.maximum(a, cloud)
    img[..., 0] = np.where(light > a, 255, 120)
    img[..., 1] = np.where(light > a, 252, 104)
    img[..., 2] = np.where(light > a, 240, 80)
    img[..., 3] = (np.clip(np.maximum(dark_mask, light * 0.8), 0, 1) * 255).astype(np.uint8)
    return _save(img, "fibre.png", "RGBA")


def ink(n=1024):
    """Where a rubber stamp's ink did not take: fine speckle, a few larger voids, a soft uneven edge pressure."""
    rng = np.random.default_rng(41)
    sp = (rng.random((n, n)) ** 16).astype(np.float32)
    sp = np.clip(sp * 4.0, 0, 1)
    voids = np.clip(pnoise(n, n, 70.0, 70.0, 42) - 2.1, 0, 1) * 2.0
    press = np.clip(pnoise(n, n, 5.0, 5.0, 43) - 1.1, 0, 1) * 0.35
    a = np.clip(sp + voids + press, 0, 1)
    img = np.zeros((n, n, 4), np.uint8)
    img[..., :3] = 255
    img[..., 3] = (a * 255).astype(np.uint8)
    return _save(img, "ink.png", "RGBA")


MAKERS = {"walnut.png": walnut, "oak.png": oak, "fibre.png": fibre, "ink.png": ink}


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
