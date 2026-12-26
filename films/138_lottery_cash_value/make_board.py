"""The textures of this film: THE DRAW STUDIO AFTER THE BROADCAST. scene.py draws the set panels, the marquee bulbs,
the LED boards, the balls, the drum, the columns and every word; this file makes the surfaces (all tiled or placed with
drawImageRect, never an image shader).

Writes (once; --force redoes it) into assets/prep/:
  drape.png     the studio's back drape (RGB, seamless): black-violet velour hanging in deep vertical folds, a soft
                sheen on each fold and a fine pile. The fibre-optic twinkles of the starcloth are drawn by scene.py.
                1024 px = DRAPE_W world px.
  acrylic.png   glossy black acrylic (RGB, seamless): faint long streaks of reflected studio light. 512 px = ACRYL_W.

    python3 films/138_lottery_cash_value/make_board.py [--force] [name ...]
"""
import pathlib
import sys

import numpy as np
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

DRAPE_W = 2600.0                # world px per drape tile
ACRYL_W = 1800.0


def pnoise(h, w, sy, sx, seed):
    """Periodic (tileable) noise, unit std: sy / sx = cut-off in cycles across the tile."""
    rng = np.random.default_rng(seed)
    n = rng.standard_normal((h, w))
    fy = np.fft.fftfreq(h)[:, None] * h / sy
    fx = np.fft.fftfreq(w)[None, :] * w / sx
    out = np.real(np.fft.ifft2(np.fft.fft2(n) * np.exp(-(fx ** 2 + fy ** 2))))
    return ((out - out.mean()) / (out.std() + 1e-9)).astype(np.float32)


def _save(img, name, mode="RGB"):
    PREP.mkdir(parents=True, exist_ok=True)
    out = PREP / name
    tmp = out.with_suffix(".tmp.png")
    Image.fromarray(img, mode).save(tmp)
    tmp.replace(out)                                   # atomic: render workers may call make() at once
    return out


def drape(n=1024):
    y, x = np.mgrid[0:n, 0:n].astype(np.float32) / n
    sway = 0.010 * pnoise(n, n, 2.0, 1.0, 3)           # the folds wander a little down the drape
    u = x + sway
    rng = np.random.default_rng(11)
    # fold height profile: a sum of whole-cycle sines (seamless), deep folds every ~1/6 of the tile
    h = np.zeros_like(u)
    dh = np.zeros_like(u)
    for cyc, amp in ((6, 1.0), (9, 0.45), (13, 0.22), (4, 0.35)):
        ph = rng.uniform(0, 2 * np.pi)
        h += amp * np.sin(2 * np.pi * cyc * u + ph)
        dh += amp * 2 * np.pi * cyc * np.cos(2 * np.pi * cyc * u + ph)
    dh /= np.abs(dh).max()
    h = (h - h.min()) / (h.max() - h.min())
    # light from the upper left: lit where the cloth faces the light (slope), dark in the deep valleys
    lit = np.clip(0.5 - 0.5 * dh, 0, 1) ** 1.3
    shade = 0.22 + 0.78 * h ** 0.9
    sheen = np.clip(1 - np.abs(dh + 0.45) / 0.5, 0, 1) ** 2.5            # a soft velvet sheen on each fold
    pile = 0.07 * pnoise(n, n, 260.0, 260.0, 5) + 0.05 * pnoise(n, n, 60.0, 30.0, 7)
    v = np.clip(shade * (0.25 + 0.75 * lit) + 0.30 * sheen * shade + pile, 0, 1.6)
    v *= 1 + 0.10 * pnoise(n, n, 1.5, 2.5, 9)                             # broad, uneven studio light
    base = np.array([7, 4, 14], np.float32)
    hi = np.array([58, 38, 92], np.float32)
    img = base[None, None, :] + (hi - base)[None, None, :] * np.clip(v, 0, 1.4)[..., None] * 0.62
    return np.clip(img, 0, 255).astype(np.uint8)


def acrylic(n=512):
    y, x = np.mgrid[0:n, 0:n].astype(np.float32) / n
    streak = 0.6 * pnoise(n, n, 40.0, 1.0, 21) + 0.4 * pnoise(n, n, 90.0, 3.0, 22)   # long horizontal reflections
    v = 0.5 + 0.5 * np.tanh(1.2 * streak)
    v = 0.25 + 0.75 * v ** 3
    fine = 0.04 * pnoise(n, n, 200.0, 200.0, 23)
    base = np.array([6, 5, 11], np.float32)
    hi = np.array([30, 24, 44], np.float32)
    img = base + (hi - base) * np.clip(v + fine, 0, 1)[..., None]
    return np.clip(img, 0, 255).astype(np.uint8)


MAKERS = {"drape.png": drape, "acrylic.png": acrylic}


def make(force=False, names=None):
    for name, fn in MAKERS.items():
        if names and name not in names:
            continue
        if force or not (PREP / name).exists():
            _save(fn(), name)


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    make("--force" in sys.argv, [a if a.endswith(".png") else a + ".png" for a in args] or None)
    for name in MAKERS:
        print(PREP / name)
