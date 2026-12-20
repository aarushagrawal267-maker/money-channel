"""The board of this film: THE SURVEYOR'S PLAT, inked on drafting linen. Tracing cloth is a fine plain-weave cotton
sized with starch: ivory with a cool cast, the threads just visible as a soft cross-grain, a few slubs (thicker
threads), uneven sizing that leaves a faint cloudy mottle, and the odd dark fibre. Everything on it (the streets,
lots, lettering, hatching, prints, the scale) is drawn by scene.py.

Writes (once; --force redoes it) into assets/prep/:
  linen.png    a seamless 2048 px tile (scene.py's LinenBoard draws it 4096 world px wide)

    python3 films/112_mcdonalds_rent/make_board.py [--force]
"""
import pathlib
import sys

import numpy as np
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"
SKILL = HERE.parents[1] / ".claude" / "skills" / "cinematic-film" / "scripts"
BASE = np.array([233, 231, 221], np.float32)          # ivory tracing linen (the film grade warms it a little)
SIZE = 2048
PERIOD = 8                                             # image px per thread (2048 / 8 = 256 threads: seamless)


def _noise(size, scale, seed):
    sys.path.insert(0, str(SKILL))
    from prep_assets import tile_noise
    return tile_noise(size, scale, seed)


def _save(img, name):
    PREP.mkdir(parents=True, exist_ok=True)
    out = PREP / name
    tmp = out.with_suffix(".tmp.png")
    Image.fromarray(img).save(tmp)
    tmp.replace(out)                                   # atomic: render workers may call make() at once
    return out


def make_linen():
    n = SIZE
    rng = np.random.default_rng(112)
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    # sizing mottle (large soft clouds) and a finer paper-like grain
    mottle = 0.020 * _noise(n, 5, 1) + 0.010 * _noise(n, 14, 2) + 0.006 * _noise(n, 90, 3)
    # plain weave: warp (vertical) and weft (horizontal) threads, each thread a little thicker or thinner (slubs)
    tw = 2 * np.pi / PERIOD
    warp_k = 1 + 0.55 * np.repeat(rng.standard_normal(n // PERIOD), PERIOD)[None, :] * (0.6 + 0.4 * _noise(n, 30, 4))
    weft_k = 1 + 0.55 * np.repeat(rng.standard_normal(n // PERIOD), PERIOD)[:, None] * (0.6 + 0.4 * _noise(n, 30, 5))
    warp = np.cos(tw * xx) * warp_k
    weft = np.cos(tw * yy) * weft_k
    over = np.sign(np.cos(np.pi * xx / PERIOD) * np.cos(np.pi * yy / PERIOD))      # which thread lies on top
    weave = 0.010 * (warp * (over > 0) + weft * (over <= 0)) + 0.004 * over
    # a few dark fibres and pale knots
    fib = np.zeros((n, n), np.float32)
    for _ in range(140):
        x0, y0 = rng.uniform(0, n, 2)
        ang = rng.uniform(0, np.pi)
        L = rng.uniform(10, 46)
        for s in np.linspace(0, L, int(L)):
            x = int(x0 + np.cos(ang) * s + 2 * np.sin(s / 7)) % n
            y = int(y0 + np.sin(ang) * s) % n
            fib[y, x] -= rng.uniform(0.05, 0.12)
    for _ in range(60):
        x, y = rng.integers(0, n, 2)
        r = rng.integers(2, 5)
        fib[max(0, y - r):y + r, max(0, x - r):x + r] += 0.025
    v = mottle + weave + fib
    img = BASE[None, None, :] * (1 + v[..., None])
    img[..., 2] += 2.5 * _noise(n, 6, 7)                # a cool / warm drift in the cloth
    return _save(img.clip(0, 255).astype(np.uint8), "linen.png")


def make(force=False):
    p = PREP / "linen.png"
    return [p if (p.exists() and not force) else make_linen()]


if __name__ == "__main__":
    for p in make(force="--force" in sys.argv):
        print(p)
