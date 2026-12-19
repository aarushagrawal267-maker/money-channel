"""The board of this film: a green ledger sheet (household-accounts paper), made once into assets/prep/ledger.png.
A seamless 1024 px tile (2458 world px): pale green paper with fibres, a faint green rule every 64 px (one ledger row
= 154 world px) and a faint double column rule once per tile. scene.py calls make() if the file is missing.

    python3 films/092_lifestyle_inflation/make_board.py [--force]
"""
import math
import pathlib
import sys

import numpy as np
from PIL import Image, ImageFilter

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE / "assets" / "prep" / "ledger.png"
SKILL = HERE.parents[1] / ".claude" / "skills" / "cinematic-film" / "scripts"
BASE = (231, 238, 223)                  # pale ledger green-cream
RULE = (150, 190, 156)                  # row rules
COLR = (150, 182, 160)                  # column rules


def make(size=1024, force=False):
    if OUT.exists() and not force:
        return OUT
    sys.path.insert(0, str(SKILL))
    from prep_assets import tile_noise
    n = 0.5 * tile_noise(size, 60, 21) + 0.3 * tile_noise(size, 8, 22) + 0.2 * tile_noise(size, 2, 23)
    rng = np.random.default_rng(24)
    fib = np.zeros((size, size), np.float32)
    for _ in range(700):                                   # short paper fibres
        x, y = rng.integers(0, size, 2); ang = rng.random() * math.pi; ln = rng.integers(6, 20)
        for k in range(ln):
            fib[int(y + k * math.sin(ang)) % size, int(x + k * math.cos(ang)) % size] += 1
    fib = np.asarray(Image.fromarray((fib.clip(0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6)), np.float32) / 255
    v = n * 0.03 - fib * 0.04
    a = np.array(BASE, np.float32)[None, None, :] * (1 + v[..., None])
    ink = np.zeros((size, size), np.float32)
    col = np.zeros((size, size), np.float32)
    for y in range(0, size, 64):                           # row rules (tile = 16 rows), slightly uneven ink
        ink[y:y + 2, :] = 0.55
        ink[y + 2:y + 3, :] = 0.18
    for x in (300, 312):                                   # one faint double column rule per tile
        col[:, x:x + 2] = 0.42
    ink *= (0.85 + 0.15 * (tile_noise(size, 30, 25) * 0.5 + 0.5)).clip(0.6, 1.0)
    a = a * (1 - ink[..., None]) + np.array(RULE, np.float32) * ink[..., None]
    a = a * (1 - col[..., None]) + np.array(COLR, np.float32) * col[..., None]
    OUT.parent.mkdir(parents=True, exist_ok=True)
    tmp = OUT.with_suffix(".tmp.png")
    Image.fromarray(a.clip(0, 255).astype(np.uint8)).save(tmp)
    tmp.replace(OUT)                                       # atomic: render workers may call make() at once
    return OUT


if __name__ == "__main__":
    print(make(force="--force" in sys.argv))
