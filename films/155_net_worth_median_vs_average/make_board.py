"""The textures of this film: THE CHECK-UP ROOM AFTER HOURS. scene.py draws the room (the painted wall, the blind
shadows, the skirting and the floor), the height posts, the family pictograms, the chart poster, the clipboards and
every word; this file makes the surfaces (tiled with drawImageRect, never an image shader).

Writes (once; --force redoes it) into assets/prep/:
  wall.png    the exam-room wall (RGB, seamless): eau-de-nil gloss enamel over plaster: a slow tonal drift, the
              orange-peel stipple of a paint roller, faint roller laps and a few scuffs. Kept low in contrast so it
              never reads as a pattern behind the lettering. 1024 px = WALL_W world px.
  paper.png   chart paper (RGB, seamless): cool white with soft fibre and a faint tooth. 1024 px = PAPER_W world px.
  lino.png    the floor (RGB, seamless): speckled sheet vinyl, grey-green. 1024 px = LINO_W world px.

    python3 films/155_net_worth_median_vs_average/make_board.py [--force] [name ...]
"""
import pathlib
import sys

import numpy as np
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

WALL_W = 2600.0
PAPER_W = 2400.0
LINO_W = 1800.0
WALL = (150, 192, 174)           # eau-de-nil paint (scene.py multiplies it down to night)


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


def wall(n=1024):
    drift = pnoise(n, n, 2.0, 2.0, 31)                              # slow tone
    laps = pnoise(n, n, 1.5, 9.0, 32)                               # roller laps: soft vertical bands
    peel = pnoise(n, n, 260.0, 230.0, 33)                           # orange-peel stipple
    peel2 = pnoise(n, n, 90.0, 80.0, 34)
    scuff = np.clip(pnoise(n, n, 14.0, 30.0, 35) - 2.3, 0, None)    # a few faint scuffs
    k = 1.0 + 0.045 * drift + 0.025 * laps + 0.022 * peel + 0.014 * peel2 - 0.05 * scuff
    base = np.array(WALL, np.float32)
    img = base[None, None, :] * k[..., None]
    return _save(np.clip(img, 0, 255).astype(np.uint8), "wall.png", "RGB")


def paper(n=1024):
    fib = pnoise(n, n, 60.0, 14.0, 41) * 0.6 + pnoise(n, n, 14.0, 60.0, 42) * 0.4
    tooth = pnoise(n, n, 300.0, 300.0, 43)
    blot = pnoise(n, n, 3.0, 3.0, 44)
    k = 1.0 + 0.010 * fib + 0.010 * tooth + 0.010 * blot
    base = np.array((244, 244, 238), np.float32)
    img = base[None, None, :] * k[..., None]
    return _save(np.clip(img, 0, 255).astype(np.uint8), "paper.png", "RGB")


def lino(n=1024):
    rng = np.random.default_rng(51)
    drift = pnoise(n, n, 3.0, 3.0, 52)
    sp = rng.random((n, n)).astype(np.float32)
    dark = (sp > 0.985).astype(np.float32)
    light = (sp < 0.012).astype(np.float32)
    k = 1.0 + 0.05 * drift - 0.35 * dark + 0.4 * light
    base = np.array((70, 84, 80), np.float32)
    img = base[None, None, :] * k[..., None]
    return _save(np.clip(img, 0, 255).astype(np.uint8), "lino.png", "RGB")


MAKERS = {"wall.png": wall, "paper.png": paper, "lino.png": lino}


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
