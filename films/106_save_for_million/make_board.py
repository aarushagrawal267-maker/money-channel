"""The board of this film: THE PANTRY WALL AT DUSK. A plastered wall seen straight on, limewashed in a deep ink navy:
soft clouds where the wash went on thicker or thinner, the criss-cross sweep of a wide brush, a few chalky blooms and
a fine grit. It is dark enough that the burned captions read on it anywhere. Everything on the wall (the oak shelves,
the glass jars and their liquid gold, the chrome taps, the embossed label tapes, the painted lettering, the price
sticker) is drawn by scene.py.

Writes (once; --force redoes it) a seamless 2048 px tile (5120 world px: scene.py's WallBoard draws it at full size):
  assets/prep/limewash.png

    python3 films/106_save_for_million/make_board.py [--force]
"""
import pathlib
import sys

import numpy as np
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"
SKILL = HERE.parents[1] / ".claude" / "skills" / "cinematic-film" / "scripts"
WASH = np.array([19, 31, 54], np.float32)           # the navy limewash
THIN = np.array([31, 47, 74], np.float32)           # where the wash is thin and the chalky base shows
DEEP = np.array([12, 20, 38], np.float32)           # where it pooled
BLOOM = np.array([58, 72, 96], np.float32)          # a chalky bloom


def _noise(size, scale, seed):
    sys.path.insert(0, str(SKILL))
    from prep_assets import tile_noise
    return tile_noise(size, scale, seed)


def _aniso(size, scale, seed, stretch=3.0, ang=-0.55):
    """Tileable noise stretched along the direction `ang` (radians): the sweep of a brush. Weighted on the FFT
    lattice, so the tile stays seamless whatever the angle."""
    rng = np.random.default_rng(seed)
    n = rng.standard_normal((size, size))
    fy = np.fft.fftfreq(size)[:, None] * size
    fx = np.fft.fftfreq(size)[None, :] * size
    ca, sa = np.cos(ang), np.sin(ang)
    u = fx * ca + fy * sa
    v = -fx * sa + fy * ca
    f = np.sqrt((u * stretch) ** 2 + v ** 2) / scale
    out = np.real(np.fft.ifft2(np.fft.fft2(n) * np.exp(-f ** 2)))
    return (out - out.mean()) / (out.std() + 1e-9)


def _save(img, name):
    PREP.mkdir(parents=True, exist_ok=True)
    out = PREP / name
    tmp = out.with_suffix(".tmp.png")
    Image.fromarray(img).save(tmp)
    tmp.replace(out)                                 # atomic: render workers may call make() at once
    return out


def _sample(a, x, y):
    """Bilinear sample of a tileable array at float pixel coords (wraps, so the tile stays seamless)."""
    n = a.shape[0]
    x0, y0 = np.floor(x).astype(int), np.floor(y).astype(int)
    fx, fy = x - x0, y - y0
    x0 %= n; y0 %= n
    x1, y1 = (x0 + 1) % n, (y0 + 1) % n
    return (a[y0, x0] * (1 - fx) * (1 - fy) + a[y0, x1] * fx * (1 - fy) + a[y1, x0] * (1 - fx) * fy + a[y1, x1] * fx * fy)


def make_wall(size=2048):
    rng = np.random.default_rng(106)
    yy, xx = np.mgrid[0:size, 0:size].astype(np.float32)
    # the wash: big soft clouds (thick / thin), two scales
    cloud = 0.7 * _noise(size, 2, 1) + 0.3 * _noise(size, 5, 2)
    thin = np.clip(0.5 + 0.30 * cloud, 0, 1) ** 1.5
    img = WASH[None, None, :] * (1 - thin[..., None]) + THIN[None, None, :] * thin[..., None]
    deep = np.clip(-0.2 - 0.45 * _noise(size, 3, 3), 0, 1) ** 1.2
    img = img * (1 - 0.55 * deep[..., None]) + DEEP[None, None, :] * 0.55 * deep[..., None]
    # the brush: two crossing families of streaks, bent into arcs by a slow warp (a wide brush swept in X's),
    # each strong where a slow mask lets it
    wx = 0.6 * _noise(size, 3, 41) + 0.4 * _noise(size, 7, 42)
    wy = 0.6 * _noise(size, 3, 43) + 0.4 * _noise(size, 7, 44)
    s1 = _sample(_aniso(size, 34, 11, stretch=4.0, ang=0.75), xx + 60 * wx, yy + 60 * wy)
    s2 = _sample(_aniso(size, 34, 12, stretch=4.0, ang=-0.8), xx - 60 * wy, yy + 60 * wx)
    m1 = np.clip(0.5 + 0.8 * _noise(size, 4, 13), 0, 1)
    strokes = m1 * s1 + (1 - m1) * s2
    img *= (1 + 0.045 * strokes)[..., None]
    img *= (1 + 0.018 * _sample(_aniso(size, 120, 14, stretch=4.0, ang=0.7), xx + 40 * wx, yy + 40 * wy))[..., None]
    # chalky blooms: a few big soft pale patches
    bl = np.clip(_noise(size, 3, 21) - 0.9, 0, None)
    bl = (bl / max(1e-6, bl.max())) ** 1.3
    img = img * (1 - 0.32 * bl[..., None]) + BLOOM[None, None, :] * 0.32 * bl[..., None]
    # grit: fine sand in the lime
    img *= (1 + 0.025 * _noise(size, 420, 31))[..., None]
    sp = rng.random((size, size))
    img[sp > 0.9994] *= 1.3
    img[sp < 0.0005] *= 0.65
    return _save(img.clip(0, 255).astype(np.uint8), "limewash.png")


def make(force=False):
    p = PREP / "limewash.png"
    return [p if (p.exists() and not force) else make_wall()]


if __name__ == "__main__":
    for p in make(force="--force" in sys.argv):
        print(p)
