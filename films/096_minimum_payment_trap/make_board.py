"""The board of this film: PLUM BRUSHED METAL, the finish of a premium metal card (deep aubergine, anodised, fine
horizontal brushing), made once into assets/prep/plum.png. A seamless 1024 px tile (2458 world px at the engine's
board tile): FFT-filtered noise is periodic by construction, and the brushing is white noise smeared along x with a
circular (wrap-around) blur, so tiles join without a seam in either direction.

    python3 films/096_minimum_payment_trap/make_board.py [--force]
"""
import pathlib
import sys

import numpy as np
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE / "assets" / "prep" / "plum.png"
SKILL = HERE.parents[1] / ".claude" / "skills" / "cinematic-film" / "scripts"
BASE = (40, 21, 46)                     # deep aubergine


def brushed(size, seed, length):
    """Horizontal brush streaks: white noise blurred along x only (circular, so the tile stays seamless)."""
    rng = np.random.default_rng(seed)
    n = rng.standard_normal((size, size))
    fx = np.fft.fftfreq(size)[None, :]
    fy = np.fft.fftfreq(size)[:, None]
    k = np.exp(-(fx * length) ** 2) * np.exp(-(fy * 1.2) ** 2 * 0.0)        # long along x, sharp along y
    out = np.real(np.fft.ifft2(np.fft.fft2(n) * k))
    return (out - out.mean()) / (out.std() + 1e-9)


def make(size=1024, force=False):
    if OUT.exists() and not force:
        return OUT
    sys.path.insert(0, str(SKILL))
    from prep_assets import tile_noise
    mottle = 0.6 * tile_noise(size, 70, 71) + 0.4 * tile_noise(size, 18, 72)       # soft anodising clouds
    fine = brushed(size, 73, 90.0)                                                   # fine brushing
    coarse = brushed(size, 74, 30.0)
    k = 1 + 0.07 * mottle + 0.045 * fine + 0.03 * coarse
    a = np.array(BASE, np.float32)[None, None, :] * k[..., None]
    # a faint violet lift in the streaks so the metal reads as plum, not brown
    a[..., 2] += 2.5 * fine
    OUT.parent.mkdir(parents=True, exist_ok=True)
    tmp = OUT.with_suffix(".tmp.png")
    Image.fromarray(a.clip(0, 255).astype(np.uint8)).save(tmp)
    tmp.replace(OUT)                                   # atomic: render workers may call make() at once
    return OUT


if __name__ == "__main__":
    print(make(force="--force" in sys.argv))
