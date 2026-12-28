"""The textures of this film: THE DEPARTURES HALL AT 3 A.M. (an airport departures hall after the last flight, seen
straight on: a wall of smoked-oak acoustic slats with black felt in the gaps). scene.py draws the split-flap boards,
the flap wall, the wayfinding signs, the light and every word; this file makes the surfaces (tiled with drawImageRect,
never an image shader) and the soft shadows.

Writes (once; --force redoes it) into assets/prep/:
  slats.png     the wall (RGB, seamless both ways, 2048 px = SLAT_TILE world px, SLATS_PER_TILE vertical slats).
  shadow.png    a soft round contact shadow (RGBA, 128 px).
  rshadow.png   a soft rounded-rect shadow (RGBA, 256 x 128).

    python3 films/172_us_64_percent_world_stocks/make_board.py [--force] [name ...]
"""
import pathlib
import sys

import numpy as np
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

SLAT_TILE = 2560.0                  # world px covered by one slats.png (2048 px)
SLATS_PER_TILE = 20
PITCH = SLAT_TILE / SLATS_PER_TILE  # 128 world px from one slat to the next
GAP = 26.0                          # world px of black felt between two slats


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


def slats(n=2048):
    rng = np.random.default_rng(172)
    k = n / SLAT_TILE                                  # texture px per world px
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    pitch = n / SLATS_PER_TILE
    col = np.floor(xx / pitch).astype(int)
    u = (xx - col * pitch) / pitch                     # 0..1 across a slat (0 = the gap at its left)
    # grain: long streaks along y (vertical slats), fine across x
    g1 = pnoise(n, n, 4.0, 300.0, 1)
    g2 = pnoise(n, n, 12.0, 900.0, 2)
    cloud = pnoise(n, n, 5.0, 5.0, 3)
    img = np.zeros((n, n, 3), np.float32)
    for s in range(SLATS_PER_TILE):
        m = col == s
        tone = rng.uniform(0.88, 1.12)
        warm = rng.uniform(-4, 6)
        base = np.array([62 + warm, 52 + warm * 0.5, 44 - warm * 0.2], np.float32) * tone   # smoked oak
        img[m] = base
        # a faint end joint somewhere along this slat (y wraps, so it stays seamless)
        jy = rng.uniform(0.05, 0.95) * n
        dj = np.abs(((yy[m] - jy + n / 2) % n) - n / 2)
        img[m] *= (0.55 + 0.45 * np.clip(dj / (3 * k * 2), 0, 1))[:, None]
    grain = 1.0 + 0.10 * g1 + 0.06 * g2 + 0.05 * cloud
    img *= grain[..., None]
    # slat edges: eased (darker at the edges, a faint sheen on the left edge where the light grazes)
    edge = np.minimum(u, 1 - u) * pitch / k            # world px from the nearest gap centre line
    half = GAP / 2
    shade = np.clip((edge - half) / 14.0, 0, 1) ** 0.7
    img *= (0.50 + 0.50 * shade)[..., None]
    hl = np.exp(-((edge - half - 6) / 4.0) ** 2) * (u < 0.5)
    img += 9 * hl[..., None]
    gap = edge < half
    felt = np.array([9, 9, 11], np.float32)
    img[gap] = felt * (1 + 0.25 * cloud[gap, None])
    return _save(np.clip(img, 0, 255).astype(np.uint8), "slats.png", "RGB")


def shadow(n=128):
    yy, xx = (np.mgrid[0:n, 0:n].astype(np.float32) + 0.5) / n - 0.5
    r = np.hypot(xx, yy) / 0.5
    a = np.clip(1 - r, 0, 1) ** 1.6 * 235
    arr = np.dstack([np.zeros((n, n, 3), np.float32), a]).astype(np.uint8)
    return _save(arr, "shadow.png", "RGBA")


def rshadow(w=256, h=128):
    yy, xx = (np.mgrid[0:h, 0:w].astype(np.float32) + 0.5)
    dx = np.maximum(np.abs(xx - w / 2) - (w / 2 - 0.22 * h), 0)
    dy = np.maximum(np.abs(yy - h / 2) - (h / 2 - 0.22 * h), 0)
    d = np.hypot(dx, dy) / (0.22 * h)
    a = np.clip(1 - d, 0, 1) ** 1.8 * 220
    arr = np.dstack([np.zeros((h, w, 3), np.float32), a]).astype(np.uint8)
    return _save(arr, "rshadow.png", "RGBA")


MAKERS = dict(slats=slats, shadow=shadow, rshadow=rshadow)


def make(force=False, names=None):
    for k, fn in MAKERS.items():
        if names and k not in names:
            continue
        if force or not (PREP / f"{k}.png").exists():
            fn()


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    make(force="--force" in sys.argv, names=args or None)
    print("made:", len(list(PREP.glob("*.png"))), "files")
