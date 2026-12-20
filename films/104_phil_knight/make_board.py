"""The board of this film: THE CINDER TRACK. A 1960s running track seen from straight above at dusk: crushed cinder,
brick-red and dark, raked and trodden, with pale ash grit and black clinker in it and the pocks of spiked shoes. The
lime lane lines, the grass of the infield, the kerb and everything laid on the track (paper race bibs, shoe boxes,
a photo print, an official's clipboard, a stopwatch, a prize ribbon, a finish tape) are drawn by scene.py.

Writes (once; --force redoes them), each a seamless 1024 px tile (2458 world px at the engine's tile):
  assets/prep/cinder.png   the track surface (also the board under everything)
  assets/prep/grass.png    the infield turf, mown in stripes that run along the straights

    python3 films/104_phil_knight/make_board.py [--force]
"""
import pathlib
import sys

import numpy as np
from PIL import Image, ImageFilter

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"
SKILL = HERE.parents[1] / ".claude" / "skills" / "cinematic-film" / "scripts"
CINDER = np.array([92, 42, 30], np.float32)        # brick-red cinder under dusk light
ASH = np.array([170, 150, 136], np.float32)        # pale ash grit
CLINKER = np.array([28, 18, 16], np.float32)       # black clinker
TURF = np.array([30, 54, 30], np.float32)          # infield grass at dusk


def _noise(size, scale, seed):
    sys.path.insert(0, str(SKILL))
    from prep_assets import tile_noise
    return tile_noise(size, scale, seed)


def _blur(a, r):
    """Gaussian blur that wraps around (keeps the tile seamless)."""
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


def _dots(size, n, r_lo, r_hi, rng):
    """n soft round grains (wrapping), radius in texture px; returns a 0..1 mask."""
    m = np.zeros((size, size), np.float32)
    yy, xx = np.mgrid[-6:7, -6:7]
    for _ in range(n):
        cx, cy = rng.integers(0, size, 2)
        r = rng.uniform(r_lo, r_hi)
        k = np.clip(1.2 - np.sqrt(xx ** 2 + (yy * rng.uniform(0.7, 1.3)) ** 2) / r, 0, 1)
        ys, xs = (cy + yy) % size, (cx + xx) % size
        m[ys, xs] = np.maximum(m[ys, xs], k)
    return m


def make_cinder(size=1024):
    rng = np.random.default_rng(104)
    # grain at three scales: single particles, clumps, and the slow patches where it is raked or trodden flat
    fine = rng.standard_normal((size, size)).astype(np.float32)
    fine = 0.6 * _blur(fine, 0.6) / (np.std(_blur(fine, 0.6)) + 1e-6) + 0.4 * fine
    clump = _noise(size, 70, 2)
    patch = 0.65 * _noise(size, 5, 3) + 0.35 * _noise(size, 11, 4)
    v = 0.085 * fine + 0.07 * clump + 0.07 * patch
    img = CINDER[None, None, :] * (1 + v[..., None])
    # a slight shift of hue in the patches: browner where it is dry, redder where it is damp
    img[..., 0] *= 1 + 0.05 * patch
    img[..., 2] *= 1 - 0.04 * patch
    # pale ash grit and black clinker
    ash = _dots(size, 2600, 0.7, 1.8, rng)
    clink = _dots(size, 1700, 0.9, 2.6, rng)
    img = img * (1 - 0.55 * ash[..., None]) + ASH[None, None, :] * 0.55 * ash[..., None]
    img = img * (1 - 0.75 * clink[..., None]) + CLINKER[None, None, :] * 0.75 * clink[..., None]
    # spike pocks: small dark pits in pairs of rows (a spike plate), scattered and turned every way
    pits = np.zeros((size, size), np.float32)
    for _ in range(26):
        cx, cy = rng.uniform(0, size, 2)
        ang = rng.uniform(0, np.pi)
        ca, sa = np.cos(ang), np.sin(ang)
        for i in range(3):
            for j in range(2):
                u, w = (i - 1) * 9.0, (j - 0.5) * 11.0
                x, y = int(cx + u * ca - w * sa) % size, int(cy + u * sa + w * ca) % size
                pits[y, x] = 1.0
    pits = _blur(pits, 1.4)
    pits /= max(1e-6, pits.max())
    img *= (1 - 0.45 * pits[..., None])
    # a faint light rim on the low side of each pit (the bulb is up and to the left)
    rim = np.roll(np.roll(pits, -2, 0), -2, 1)
    img += (10 * np.clip(rim - pits, 0, 1))[..., None]
    return _save(img.clip(0, 255).astype(np.uint8), "cinder.png")


def make_grass(size=1024):
    rng = np.random.default_rng(1041)
    blades = rng.standard_normal((size, size)).astype(np.float32)
    blades = 0.5 * blades + 0.5 * _blur(blades, 0.7) / (np.std(_blur(blades, 0.7)) + 1e-6)
    patch = 0.6 * _noise(size, 6, 12) + 0.4 * _noise(size, 18, 13)
    xx = np.arange(size, dtype=np.float32)[None, :]
    stripes = np.sin(2 * np.pi * xx * 2 / size)                 # two mown stripes per tile, along the straights
    stripes = np.sign(stripes) * np.abs(stripes) ** 0.35
    v = 0.12 * blades + 0.06 * patch + 0.07 * stripes
    img = TURF[None, None, :] * (1 + v[..., None])
    img[..., 1] *= 1 + 0.03 * patch
    return _save(img.clip(0, 255).astype(np.uint8), "grass.png")


def make(force=False):
    out = []
    for name, fn in (("cinder.png", make_cinder), ("grass.png", make_grass)):
        p = PREP / name
        out.append(p if (p.exists() and not force) else fn())
    return out


if __name__ == "__main__":
    for p in make(force="--force" in sys.argv):
        print(p)
