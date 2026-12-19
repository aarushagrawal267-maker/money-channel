"""The board of this film: deep green engraved security paper (the paper of a share certificate or a banknote),
made once into assets/prep/certificate.png. A seamless 1024 px tile (2458 world px): bottle-green ground with a
little paper noise and faint guilloche engraving: two families of sine waves in opposite phase that cross like a
rope (the classic share-certificate border), plus a finer, slower family between them. Every wave repeats exactly
across the tile (integer periods), so the tiles join without a seam. scene.py calls make() if the file is missing.

    python3 films/094_dividends_buybacks/make_board.py [--force]
"""
import math
import pathlib
import sys

import numpy as np
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE / "assets" / "prep" / "certificate.png"
SKILL = HERE.parents[1] / ".claude" / "skills" / "cinematic-film" / "scripts"
BASE = (12, 33, 27)                     # deep bottle green
LINE = (40, 84, 66)                     # engraving
FINE = (28, 62, 49)


def _waves(size, spacing, amp, periods, phase, width):
    """Intensity 0..1 of a family of parallel sine lines y = k*spacing + amp*sin(2*pi*periods*x/size + phase)."""
    y, x = np.mgrid[0:size, 0:size].astype(np.float32)
    off = amp * np.sin(2 * math.pi * periods * x / size + phase)
    v = (y - off) / spacing
    d = np.abs(v - np.round(v)) * spacing                     # vertical distance to the nearest line, px
    slope = amp * 2 * math.pi * periods / size * np.cos(2 * math.pi * periods * x / size + phase)
    d = d / np.sqrt(1 + slope ** 2)                           # true distance (lines stay the same weight on the slopes)
    return np.exp(-(d / width) ** 2)


def make(size=1024, force=False):
    if OUT.exists() and not force:
        return OUT
    sys.path.insert(0, str(SKILL))
    from prep_assets import tile_noise
    assert size % 64 == 0
    n = 0.6 * tile_noise(size, 70, 41) + 0.4 * tile_noise(size, 10, 42)
    a = np.array(BASE, np.float32)[None, None, :] * (1 + 0.05 * n[..., None])
    rope = np.maximum(_waves(size, 64, 15, 4, 0.0, 1.5), _waves(size, 64, 15, 4, math.pi, 1.5))
    fine = _waves(size, 16, 5, 8, 1.1, 0.9)
    k_fine = 0.40 * fine * (1 - rope)
    k_rope = 0.55 * rope * (0.85 + 0.15 * (tile_noise(size, 40, 43) * 0.5 + 0.5)).clip(0.6, 1.0)
    a = a * (1 - k_fine[..., None]) + np.array(FINE, np.float32) * k_fine[..., None]
    a = a * (1 - k_rope[..., None]) + np.array(LINE, np.float32) * k_rope[..., None]
    OUT.parent.mkdir(parents=True, exist_ok=True)
    tmp = OUT.with_suffix(".tmp.png")
    Image.fromarray(a.clip(0, 255).astype(np.uint8)).save(tmp)
    tmp.replace(OUT)                                       # atomic: render workers may call make() at once
    return OUT


if __name__ == "__main__":
    print(make(force="--force" in sys.argv))
