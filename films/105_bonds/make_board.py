"""The board of this film: THE BANK COUNTER AT NIGHT. A slab of black Portoro-style marble seen from straight above:
near-black stone with a soft cloud in it, a loose network of warm gold veins (the stone's own colour, not paint),
fine grey-white threads that cross them, and a few glints of calcite. Everything on the counter (gilt lettering, the
IOU card, the engraved certificates, the brass price tags, the rate board, the seesaw) is drawn by scene.py.

Writes (once; --force redoes it) a seamless 2048 px tile (4916 world px: scene.py's MarbleBoard draws it at full size):
  assets/prep/marble.png

    python3 films/105_bonds/make_board.py [--force]
"""
import pathlib
import sys

import numpy as np
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"
SKILL = HERE.parents[1] / ".claude" / "skills" / "cinematic-film" / "scripts"
STONE = np.array([17, 17, 19], np.float32)          # polished black stone
CLOUD = np.array([30, 28, 27], np.float32)          # the lighter cloud in it
GOLD_V = np.array([150, 116, 58], np.float32)       # Portoro's gold veins
WHITE_V = np.array([150, 148, 144], np.float32)     # fine calcite threads


def _noise(size, scale, seed):
    sys.path.insert(0, str(SKILL))
    from prep_assets import tile_noise
    return tile_noise(size, scale, seed)


def _sample(a, x, y):
    """Bilinear sample of a tileable array at float pixel coords (wraps, so the tile stays seamless)."""
    n = a.shape[0]
    x0, y0 = np.floor(x).astype(int), np.floor(y).astype(int)
    fx, fy = x - x0, y - y0
    x0 %= n; y0 %= n
    x1, y1 = (x0 + 1) % n, (y0 + 1) % n
    return (a[y0, x0] * (1 - fx) * (1 - fy) + a[y0, x1] * fx * (1 - fy) + a[y1, x0] * (1 - fx) * fy + a[y1, x1] * fx * fy)


def _save(img, name):
    PREP.mkdir(parents=True, exist_ok=True)
    out = PREP / name
    tmp = out.with_suffix(".tmp.png")
    Image.fromarray(img).save(tmp)
    tmp.replace(out)                                 # atomic: render workers may call make() at once
    return out


def _aniso(size, scale, seed, stretch=3.0, ang=-0.55):
    """Tileable noise stretched along the direction `ang` (radians): long streaks, as veins run in a slab. The
    weighting is done on the FFT lattice, so the tile stays seamless whatever the angle."""
    rng = np.random.default_rng(seed)
    n = rng.standard_normal((size, size))
    fy = np.fft.fftfreq(size)[:, None] * size
    fx = np.fft.fftfreq(size)[None, :] * size
    ca, sa = np.cos(ang), np.sin(ang)
    u = fx * ca + fy * sa                    # along the streak: low frequency
    v = -fx * sa + fy * ca                   # across it: higher frequency
    f = np.sqrt((u * stretch) ** 2 + v ** 2) / scale
    out = np.real(np.fft.ifft2(np.fft.fft2(n) * np.exp(-f ** 2)))
    return (out - out.mean()) / (out.std() + 1e-9)


def make_marble(size=2048):
    rng = np.random.default_rng(105)
    yy, xx = np.mgrid[0:size, 0:size].astype(np.float32)
    # the stone: a soft cloud at two scales
    cloud = 0.6 * _noise(size, 6, 1) + 0.4 * _noise(size, 14, 2)
    cl = np.clip(0.45 + 0.25 * cloud, 0, 1)
    img = STONE[None, None, :] * (1 - cl[..., None]) + CLOUD[None, None, :] * cl[..., None]
    img *= (1 + 0.035 * _noise(size, 160, 3))[..., None]                       # fine mottling
    wx = 0.6 * _noise(size, 8, 11) + 0.4 * _noise(size, 18, 12)                # the stone flowed before it set
    wy = 0.6 * _noise(size, 8, 13) + 0.4 * _noise(size, 18, 14)
    # GOLD veins: the zero line of a streaky warped field (one level only: branching streaks, no contour rings);
    # strong where a slow mask allows, fading out elsewhere
    f = _aniso(size, 5, 21, stretch=4.5)
    g = _sample(f, xx + 70 * wx, yy + 70 * wy)
    width = np.clip(0.065 + 0.05 * _noise(size, 10, 23), 0.02, 0.10)          # veins swell and thin
    core = np.exp(-(g / width) ** 2)
    halo = np.exp(-(g / 0.5) ** 2)
    mask = np.clip(0.45 + 0.6 * _noise(size, 3, 24), 0, 1) ** 1.4
    gold = (0.6 * core + 0.05 * halo) * mask
    # a second, finer gold family: thin branches off the main veins
    f2 = _aniso(size, 11, 26, stretch=3.2, ang=-0.4)
    g2 = _sample(f2, xx + 60 * wy, yy + 60 * wx)
    gold2 = 0.45 * np.exp(-(g2 / 0.05) ** 2) * np.clip(0.05 + 0.7 * _noise(size, 5, 27), 0, 1) ** 3
    gold = np.clip(gold + gold2 * (1 - gold), 0, 0.85)
    tint = 1 + 0.22 * _noise(size, 18, 25)
    img = img * (1 - gold[..., None]) + (GOLD_V[None, None, :] * tint[..., None]) * gold[..., None]
    # WHITE threads: thin, crossing the gold at another angle
    h = _sample(_aniso(size, 9, 31, stretch=3.5, ang=0.9), xx + 90 * wy, yy - 80 * wx)
    thread = np.exp(-(h / 0.035) ** 2) * np.clip(0.0 + 0.7 * _noise(size, 5, 33), 0, 1) ** 2
    img = img * (1 - 0.3 * thread[..., None]) + WHITE_V[None, None, :] * 0.3 * thread[..., None]
    # calcite glints
    sp = rng.random((size, size)) > 0.99985
    img[sp] = img[sp] * 0.45 + np.array([200, 190, 170], np.float32) * 0.55
    return _save(img.clip(0, 255).astype(np.uint8), "marble.png")


def make(force=False):
    p = PREP / "marble.png"
    return [p if (p.exists() and not force) else make_marble()]


if __name__ == "__main__":
    for p in make(force="--force" in sys.argv):
        print(p)
