"""The textures of this film: THE TOWER IN THE MONSOON. scene.py draws the lattice tower, the antennas, the beacons, the
enamel plates, the signal rings and every word; this file makes the surfaces (all tiled or placed with drawImageRect,
never an image shader).

Writes (once; --force redoes it) into assets/prep/:
  sky.png      the monsoon night sky (RGB, seamless): low rain clouds in deep blue-black, lit from below in places by a
               faint sodium glow. 1024 px = SKY_W world px. scene.py lays a world-anchored gradient over it (colder up
               the tower, warmer at its foot).
  enamel.png   white vitreous enamel (RGB, seamless): a warm white with soft mottling, fine pits and faint vertical
               water runs. 512 px = ENAMEL_W world px.
  drops.png    rain beaded on the enamel (RGBA, seamless): small round drops, a dark rim below and a bright catch-light
               above each. 512 px = DROPS_W world px.
  rain.png     falling rain (RGBA, seamless): thin slanted streaks of different lengths and strengths. 1024 px = RAIN_W
               world px; scene.py scrolls it down a whole number of tiles per loop.

    python3 films/139_jio_100m_170_days/make_board.py [--force] [name ...]
"""
import pathlib
import sys

import numpy as np
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

SKY_W = 6400.0                  # world px per sky tile
ENAMEL_W = 1700.0
DROPS_W = 1500.0
RAIN_W = 2600.0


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


def sky(n=1024):
    big = pnoise(n, n, 3.0, 5.0, 1)                    # cloud masses, wider than tall
    mid = pnoise(n, n, 9.0, 14.0, 2)
    fine = pnoise(n, n, 40.0, 60.0, 3)
    v = 0.55 * big + 0.32 * mid + 0.13 * fine
    cloud = np.clip(0.5 + 0.38 * v, 0, 1) ** 1.6       # 0 = gap (deep sky), 1 = lit underside of a cloud
    glow = np.clip(pnoise(n, n, 2.0, 2.0, 4) * 0.5 + 0.35, 0, 1) ** 2   # where the city's sodium light catches
    deep = np.array([4, 8, 18], np.float32)
    blue = np.array([24, 40, 70], np.float32)
    sod = np.array([86, 58, 40], np.float32)
    img = deep + (blue - deep) * cloud[..., None] + (sod - blue) * (cloud * glow * 0.55)[..., None]
    img += 2.0 * pnoise(n, n, 200.0, 200.0, 5)[..., None]
    return np.clip(img, 0, 255).astype(np.uint8)


def enamel(n=512):
    mott = pnoise(n, n, 5.0, 5.0, 11)
    pits = pnoise(n, n, 160.0, 160.0, 12)
    runs = pnoise(n, n, 2.0, 70.0, 13)                 # long vertical water runs
    v = 0.02 * mott + 0.012 * pits - 0.016 * np.clip(runs, 0, None)
    base = np.array([238, 236, 228], np.float32)
    img = base[None, None, :] * (1 + v)[..., None]
    img[..., 2] += 3.0 * mott                          # a little cooler where the glaze is thicker
    return np.clip(img, 0, 255).astype(np.uint8)


def drops(n=512):
    rng = np.random.default_rng(21)
    img = np.zeros((n, n, 4), np.float32)
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    for _ in range(260):
        cx, cy = rng.uniform(0, n), rng.uniform(0, n)
        r = rng.uniform(1.6, 5.5) if rng.uniform() < 0.9 else rng.uniform(6.0, 9.0)
        x0, x1 = int(cx - r - 3), int(cx + r + 4)
        y0, y1 = int(cy - r - 3), int(cy + r + 4)
        for oy in (0, n, -n):
            for ox in (0, n, -n):
                ys, xs = slice(max(0, y0 + oy), min(n, y1 + oy)), slice(max(0, x0 + ox), min(n, x1 + ox))
                if ys.start >= ys.stop or xs.start >= xs.stop:
                    continue
                dx = xx[ys, xs] - (cx + ox)
                dy = yy[ys, xs] - (cy + oy)
                d = np.sqrt(dx ** 2 + (dy * 1.08) ** 2) / r
                body = np.clip(1 - d, 0, 1)
                rim = np.clip(1 - np.abs(d - 0.85) / 0.22, 0, 1) * (dy > 0)          # shadowed lower rim
                hi = np.clip(1 - np.hypot(dx + 0.3 * r, dy + 0.35 * r) / (0.32 * r), 0, 1)   # catch-light
                a_dark = 0.45 * rim + 0.10 * body
                a_hi = 0.85 * hi
                cur = img[ys, xs]
                # dark rim (blue-grey), then the catch-light (white) on top
                cur[..., :3] = cur[..., :3] * (1 - a_dark[..., None]) + np.array([70, 80, 96]) * a_dark[..., None]
                cur[..., 3] = np.maximum(cur[..., 3], a_dark * 255)
                cur[..., :3] = cur[..., :3] * (1 - a_hi[..., None]) + 255 * a_hi[..., None]
                cur[..., 3] = np.maximum(cur[..., 3], a_hi * 255)
    return np.clip(img, 0, 255).astype(np.uint8)


def rain(n=1024):
    rng = np.random.default_rng(31)
    img = np.zeros((n, n), np.float32)
    slant = 0.16                                       # streaks lean right as they fall (wind)
    for _ in range(520):
        x, y = rng.uniform(0, n), rng.uniform(0, n)
        ln = rng.uniform(30, 120)
        a = rng.uniform(0.25, 1.0) ** 1.5
        steps = int(ln)
        for k in range(steps):
            yy = (y + k) % n
            xx = (x + k * slant) % n
            xi, yi = int(xx), int(yy)
            fx = xx - xi
            w = a * (0.35 + 0.65 * np.sin(np.pi * k / steps))
            img[yi, xi] = max(img[yi, xi], w * (1 - fx))
            img[yi, (xi + 1) % n] = max(img[yi, (xi + 1) % n], w * fx)
    out = np.zeros((n, n, 4), np.float32)
    out[..., 0], out[..., 1], out[..., 2] = 200, 214, 236
    out[..., 3] = np.clip(img * 255, 0, 255)
    return out.astype(np.uint8)


MAKERS = {"sky.png": (sky, "RGB"), "enamel.png": (enamel, "RGB"), "drops.png": (drops, "RGBA"), "rain.png": (rain, "RGBA")}


def make(force=False, names=None):
    for name, (fn, mode) in MAKERS.items():
        if names and name not in names:
            continue
        if force or not (PREP / name).exists():
            _save(fn(), name, mode)


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    make("--force" in sys.argv, [a if a.endswith(".png") else a + ".png" for a in args] or None)
    for name in MAKERS:
        print(PREP / name)
