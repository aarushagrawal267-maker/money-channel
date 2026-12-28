"""The textures of this film: THE COUCH IN TV LIGHT (a rust corduroy sofa seen from above at night).
scene.py draws the TV, the cards, the slips, the tags, the light and every word; this file makes the surfaces (tiled
with drawImageRect, never an image shader) and a few soft sprites.

Writes (once; --force redoes it) into assets/prep/:
  cord.png     wide-wale corduroy (RGB, seamless): 32 rounded wales across the tile (along y), fine pile, a crushed-nap
               mottle and a few lighter rubbed streaks. 1024 px = CORD_W world px.
  paper.png    paper grain (L, seamless, 512 px): fibres and a soft cloud, multiplied over cards and slips.
  shadow.png   a soft round contact shadow (RGBA, 128 px); rshadow.png a soft rounded-rect shadow (RGBA, 256 x 128).

    python3 films/165_rent_to_own_tv/make_board.py [--force] [name ...]
"""
import math
import pathlib
import sys

import numpy as np
from PIL import Image, ImageFilter

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

CORD_W = 1024.0                    # world px covered by one cord.png: one wale = 32 world px
PAPER_W = 900.0
WALES = 32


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


def cord(n=1024):
    P = n // WALES
    xx = (np.arange(n, dtype=np.float32) + 0.5)[None, :].repeat(n, 0)
    wob = pnoise(n, n, 6.0, 3.0, 3) * 0.9                   # wales wander a hair
    u = ((xx + wob) % P) / P
    ridge = np.sin(np.pi * u) ** 0.55                       # rounded tops, sharp valleys
    slope = np.cos(np.pi * u)                               # lit from the left: the left flank of each wale glows
    pile = pnoise(n, n, 260.0, 60.0, 5)                     # fibres run along the wale (y)
    fine = pnoise(n, n, 420.0, 420.0, 6)
    nap = pnoise(n, n, 3.0, 3.0, 7) * 0.7 + pnoise(n, n, 7.0, 5.0, 8) * 0.3     # crushed-nap mottle
    rub = np.clip(pnoise(n, n, 1.5, 9.0, 9), 0, None)       # a few lighter rubbed streaks along y
    v = 0.30 + 0.62 * ridge + 0.10 * slope * ridge
    v *= 1 + 0.10 * pile + 0.05 * fine
    v *= 1 + 0.10 * nap + 0.06 * rub
    base = np.array([150, 70, 38], np.float32)              # burnt rust
    img = base[None, None, :] * v[..., None]
    sheen = (ridge ** 6) * (0.5 + 0.5 * np.clip(nap, -1, 1))  # pile sheen on the ridge tops
    img += np.stack([22 * sheen, 12 * sheen, 8 * sheen], -1)
    valley = (1 - ridge) ** 3
    img = img * (1 - 0.55 * valley[..., None]) + np.array([20, 8, 4], np.float32) * (0.55 * valley[..., None])
    return _save(np.clip(img, 0, 255).astype(np.uint8), "cord.png", "RGB")


def paper(n=512):
    fib = pnoise(n, n, 180.0, 40.0, 21) * 0.5 + pnoise(n, n, 40.0, 180.0, 22) * 0.5
    cloud = pnoise(n, n, 4.0, 4.0, 23)
    speck = (np.random.default_rng(24).random((n, n)) > 0.9985).astype(np.float32)
    speck = np.asarray(Image.fromarray((speck * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8)), np.float32) / 255
    v = 236 + 7 * fib + 6 * cloud - 70 * speck
    return _save(np.clip(v, 0, 255).astype(np.uint8), "paper.png", "L")


def shadow(n=128):
    yy, xx = (np.mgrid[0:n, 0:n].astype(np.float32) + 0.5) / n - 0.5
    r = np.hypot(xx, yy) / 0.5
    a = np.clip(1 - r, 0, 1) ** 1.6 * 235
    arr = np.dstack([np.zeros((n, n, 3), np.float32), a]).astype(np.uint8)
    return _save(arr, "shadow.png", "RGBA")


def rshadow(w=256, h=128):
    yy, xx = (np.mgrid[0:h, 0:w].astype(np.float32) + 0.5)
    dx = np.maximum(np.abs(xx - w / 2) - (w / 2 - 0.22 * h), 0)
    dy = np.maximum(np.abs(yy - h / 2) - (h / 2 - 0.22 * h), 0)
    d = np.hypot(dx, dy) / (0.22 * h)
    a = np.clip(1 - d, 0, 1) ** 1.8 * 220
    arr = np.dstack([np.zeros((h, w, 3), np.float32), a]).astype(np.uint8)
    return _save(arr, "rshadow.png", "RGBA")


MAKERS = dict(cord=cord, paper=paper, shadow=shadow, rshadow=rshadow)


def make(force=False, names=None):
    for k, fn in MAKERS.items():
        if names and k not in names:
            continue
        if force or not (PREP / f"{k}.png").exists():
            fn()


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    make(force="--force" in sys.argv, names=args or None)
    print("made:", ", ".join(sorted(p.name for p in PREP.glob("*.png"))))
