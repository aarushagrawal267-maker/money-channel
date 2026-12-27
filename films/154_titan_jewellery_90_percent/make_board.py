"""The textures of this film: THE JEWELLER'S SHOWCASE AT NIGHT. scene.py draws the trays, the lacquer and brass, the
gold lettering, the dial, the watch, the bangles, the tags and every word; this file makes the two surfaces (tiled
with drawImageRect, never an image shader).

Writes (once; --force redoes it) into assets/prep/:
  velvet.png  the showcase floor (RGB, seamless): deep emerald crushed velvet. Four layers: a slow tonal drift, soft
              stretched patches of sheen (the crushed pile), fine streaks along the pile and a nap grain. Kept low in contrast so it never reads as a pattern behind the type.
              1024 px = VELVET_W world px.
  paper.png   the ivory page of the annual-report recreation (RGB, seamless): cream with soft fibre and a faint
              tooth. 1024 px = PAPER_W world px.

    python3 films/154_titan_jewellery_90_percent/make_board.py [--force] [name ...]
"""
import pathlib
import sys

import numpy as np
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

VELVET_W = 2600.0
PAPER_W = 2400.0
BG = (4, 26, 20)                 # the velvet's deepest shade (scene.py uses the same)
VELVET = (12, 58, 45)            # its middle tone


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


def velvet(n=1024):
    drift = pnoise(n, n, 2.0, 2.0, 11)                              # slow tone
    patch = pnoise(n, n, 6.0, 4.0, 12) + 0.5 * pnoise(n, n, 10.0, 7.0, 16)     # crushed pile: soft, stretched patches
    sheen = np.tanh(patch * 1.4)
    streak = pnoise(n, n, 48.0, 9.0, 13)                            # pile direction: fine streaks
    nap = pnoise(n, n, 160.0, 160.0, 14) * 0.5 + pnoise(n, n, 420.0, 300.0, 15) * 0.5
    k = 1.0 + 0.08 * drift + 0.12 * sheen + 0.045 * streak + 0.04 * nap
    base = np.array(VELVET, np.float32)
    img = base[None, None, :] * k[..., None]
    img += np.array([0.0, 4.0, 3.0], np.float32)[None, None, :] * np.clip(sheen, 0, 1)[..., None]   # sheen is greener
    return _save(np.clip(img, 0, 255).astype(np.uint8), "velvet.png", "RGB")


def paper(n=1024):
    fib = pnoise(n, n, 60.0, 14.0, 21) * 0.6 + pnoise(n, n, 14.0, 60.0, 22) * 0.4
    tooth = pnoise(n, n, 300.0, 300.0, 23)
    blot = pnoise(n, n, 3.0, 3.0, 24)
    k = 1.0 + 0.012 * fib + 0.010 * tooth + 0.012 * blot
    base = np.array((240, 232, 214), np.float32)
    img = base[None, None, :] * k[..., None]
    return _save(np.clip(img, 0, 255).astype(np.uint8), "paper.png", "RGB")


MAKERS = {"velvet.png": velvet, "paper.png": paper}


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
