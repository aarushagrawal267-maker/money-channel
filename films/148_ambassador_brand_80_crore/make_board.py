"""The textures of this film: THE LAST AMBASSADORS UNDER A GARAGE BULB. scene.py draws the bodywork panels (paint,
seams, chrome trim, rubber seals), the props and every wiped word; this file makes the surfaces (all tiled or placed
with drawImageRect, never an image shader).

Writes (once; --force redoes it) into assets/prep/:
  grime.png   the grime over the paint (RGBA, seamless): a dark brown-grey film of road dust and soot, cloudy, with
              vertical rain runs (cleaner streaks and darker drip tails), fine dust speckle and a few old smudges.
              1024 px = GRIME_W world px. Alpha carries how thick it is.
  wipe.png    the finger-wipe mask (RGBA, seamless, alpha only): streaks of grime left inside a wiped stroke, running
              along x; used with kDstOut over the clean paint of a wiped letter. 1024 px = WIPE_W.
  speck.png   dust specks (RGBA, seamless): light dust dots that sit on top of everything, chrome included.
              1024 px = SPECK_W.

    python3 films/148_ambassador_brand_80_crore/make_board.py [--force] [name ...]
"""
import math
import pathlib
import sys

import numpy as np
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

GRIME_W = 3400.0                # world px per grime tile
WIPE_W = 1300.0                 # world px per wipe-mask tile
SPECK_W = 2600.0                # world px per speck tile
GRIME_RGB = (46, 40, 34)        # the colour of the grime film (alpha in the png)


def pnoise(h, w, sy, sx, seed):
    """Periodic (tileable) noise, unit std: sy / sx = cut-off in cycles across the tile."""
    rng = np.random.default_rng(seed)
    n = rng.standard_normal((h, w))
    fy = np.fft.fftfreq(h)[:, None] * h / sy
    fx = np.fft.fftfreq(w)[None, :] * w / sx
    out = np.real(np.fft.ifft2(np.fft.fft2(n) * np.exp(-(fx ** 2 + fy ** 2))))
    return ((out - out.mean()) / (out.std() + 1e-9)).astype(np.float32)


def _save(img, name, mode="RGBA"):
    PREP.mkdir(parents=True, exist_ok=True)
    out = PREP / name
    tmp = out.with_suffix(".tmp.png")
    Image.fromarray(img, mode).save(tmp)
    tmp.replace(out)                                   # atomic: render workers may call make() at once
    return out


def _blur_x(a, r):
    """Wrapped box blur along x (r px), three passes ~ gaussian."""
    for _ in range(3):
        c = np.cumsum(np.concatenate([a[:, -r:], a, a[:, :r]], axis=1), axis=1)
        a = (c[:, 2 * r:] - c[:, :-2 * r]) / (2 * r)
        a = a[:, :a.shape[1]]
    return a


def _blur_y(a, r):
    return _blur_x(a.T, r).T


def grime(n=1024):
    rng = np.random.default_rng(21)
    cloud = pnoise(n, n, 2.5, 2.5, 22)
    cloud2 = pnoise(n, n, 8.0, 8.0, 23)
    fine = pnoise(n, n, 200.0, 200.0, 24)
    alpha = 0.80 + 0.07 * cloud + 0.04 * cloud2 + 0.03 * fine
    # rain runs: thin vertical streaks, washed cleaner, with darker tails where the drop stopped
    runs = np.zeros((n, n), np.float32)
    tails = np.zeros((n, n), np.float32)
    for _ in range(150):
        x = rng.uniform(0, n)
        y0 = rng.uniform(0, n)
        ln = rng.uniform(60, 520)
        wd = rng.uniform(1.2, 4.5)
        xs = np.arange(n, dtype=np.float32)
        dx = np.minimum(np.abs(xs - x), n - np.abs(xs - x))
        prof = np.exp(-(dx / wd) ** 2)
        ys = (np.arange(n) - y0) % n
        wob = 0.0
        along = np.clip(1 - ys / ln, 0, 1) * (ys < ln)
        k = rng.uniform(0.4, 1.0)
        runs += k * along[:, None] * prof[None, :]
        ty = (y0 + ln) % n
        dy = np.minimum(np.abs(np.arange(n) - ty), n - np.abs(np.arange(n) - ty))
        tails += k * np.exp(-(dy / (wd * 2.2)) ** 2)[:, None] * prof[None, :]
    alpha -= 0.22 * np.clip(runs, 0, 1.2)
    alpha += 0.10 * np.clip(tails, 0, 1)
    # dust speckle (fine grit)
    sp = np.zeros((n, n), np.float32)
    for _ in range(9000):
        x, y = rng.integers(0, n, 2)
        sp[y, x] += rng.uniform(-1, 1)
    alpha += 0.05 * np.clip(sp, -1, 1)
    # old smudges: soft ovals, cleaner
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    for _ in range(7):
        cx, cy = rng.uniform(0, n, 2)
        rx, ry = rng.uniform(40, 120), rng.uniform(20, 60)
        ang = rng.uniform(0, math.pi)
        for ox in (-n, 0, n):
            for oy in (-n, 0, n):
                u = (xx - cx - ox) * math.cos(ang) + (yy - cy - oy) * math.sin(ang)
                v = -(xx - cx - ox) * math.sin(ang) + (yy - cy - oy) * math.cos(ang)
                alpha -= 0.08 * np.exp(-((u / rx) ** 2 + (v / ry) ** 2))
    alpha = np.clip(alpha, 0.35, 0.95)
    tint = 1 + 0.10 * pnoise(n, n, 4.0, 4.0, 25)
    rgb = np.stack([np.clip(GRIME_RGB[i] * tint, 0, 255) for i in range(3)], -1)
    img = np.concatenate([rgb, (alpha * 255)[..., None]], -1).astype(np.uint8)
    return _save(img, "grime.png")


def wipe(n=1024):
    """Grime left inside a finger stroke: long streaks along x (the finger's ridges), patchy."""
    rng = np.random.default_rng(31)
    s = rng.standard_normal((n, n)).astype(np.float32)
    s = _blur_x(s, 40)
    s = _blur_y(s, 2)
    s = (s - s.mean()) / (s.std() + 1e-9)
    patch = pnoise(n, n, 6.0, 3.0, 32)
    a = np.clip(0.45 * s + 0.35 * patch - 0.25, 0, 1) ** 1.3
    img = np.zeros((n, n, 4), np.uint8)
    img[..., :3] = 255
    img[..., 3] = (np.clip(a, 0, 1) * 255).astype(np.uint8)
    return _save(img, "wipe.png")


def speck(n=1024):
    rng = np.random.default_rng(41)
    a = np.zeros((n, n), np.float32)
    for _ in range(1600):
        x, y = rng.uniform(0, n, 2)
        r = rng.uniform(0.5, 1.8)
        k = rng.uniform(0.25, 0.8)
        xi, yi = int(x), int(y)
        for dy in range(-2, 3):
            for dx in range(-2, 3):
                d = math.hypot(dx + xi - x, dy + yi - y)
                if d < r + 1:
                    a[(yi + dy) % n, (xi + dx) % n] = max(a[(yi + dy) % n, (xi + dx) % n], k * max(0.0, min(1.0, r + 0.5 - d)))
    img = np.zeros((n, n, 4), np.uint8)
    img[..., 0], img[..., 1], img[..., 2] = 200, 188, 168
    img[..., 3] = (a * 255).astype(np.uint8)
    return _save(img, "speck.png")


MAKERS = {"grime.png": grime, "wipe.png": wipe, "speck.png": speck}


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
