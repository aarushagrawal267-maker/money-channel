"""The textures of this film: THE CABLE WORKS FLOOR AT NIGHT. scene.py draws the floor's painted lines, the plywood
cable drums, the cables, every stencil, tag and number; this file makes the surfaces (all tiled or placed with
drawImageRect, never an image shader).

Writes (once; --force redoes it) into assets/prep/:
  concrete.png  the factory floor (RGB, seamless): dark power-trowelled concrete, broad cloudy mottling, fine
                aggregate speckle, faint trowel swirls, a few hairline cracks and darker oil patches. 1024 px = CONC_W.
  wear.png      the wear mask (RGBA, seamless, alpha only): specks and scuffs where paint and stencil ink have worn
                through, used with kDstOut over lettering. 1024 px = WEAR_W.
  ply.png       birch-plywood face veneer (RGB, seamless): pale birch with long wavy grain along x, a soft rotary-cut
                figure and a few oval 'football' patch plugs. 1024 px = PLY_W world px.

    python3 films/147_nokia_still_19_billion/make_board.py [--force] [name ...]
"""
import math
import pathlib
import sys

import numpy as np
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

CONC_W = 3600.0                 # world px per concrete tile
PLY_W = 2600.0                  # world px per plywood tile
WEAR_W = 1500.0                 # world px per wear-mask tile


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


def concrete(n=1024):
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    cloud = pnoise(n, n, 3.0, 3.0, 11)
    cloud2 = pnoise(n, n, 9.0, 9.0, 12)
    grain = pnoise(n, n, 260.0, 260.0, 13)
    v = 1 + 0.07 * cloud + 0.035 * cloud2 + 0.035 * grain
    rng = np.random.default_rng(14)
    # aggregate: small light and dark flecks (wrapped)
    agg = np.zeros((n, n), np.float32)
    for _ in range(2600):
        x0, y0 = rng.uniform(0, n, 2)
        r = rng.uniform(0.6, 2.2)
        s = rng.choice([-1.0, 1.0], p=[0.45, 0.55]) * rng.uniform(0.25, 1.0)
        xi, yi = int(x0), int(y0)
        for dy in range(-3, 4):
            for dx in range(-3, 4):
                d = math.hypot(dx + xi - x0, dy + yi - y0)
                if d < r + 1:
                    agg[(yi + dy) % n, (xi + dx) % n] += s * max(0.0, min(1.0, r + 0.5 - d))
    v += 0.06 * np.clip(agg, -1.5, 1.5)
    # trowel swirls: faint arcs
    sw = np.zeros((n, n), np.float32)
    for _ in range(18):
        cx, cy = rng.uniform(0, n, 2)
        R = rng.uniform(60, 220)
        for ox in (-n, 0, n):
            for oy in (-n, 0, n):
                d = np.hypot(xx - cx - ox, yy - cy - oy)
                ang = np.arctan2(yy - cy - oy, xx - cx - ox)
                arc = (np.sin(ang * 1.0 + rng.uniform(0, 6)) > 0.2)
                sw += arc * np.exp(-((d - R) / 5.0) ** 2) * 0.5
    v += 0.025 * np.clip(sw, 0, 1)
    # hairline cracks: random walks (wrapped)
    cr = np.zeros((n, n), np.float32)
    for _ in range(5):
        x, y = rng.uniform(0, n, 2)
        a = rng.uniform(0, 2 * math.pi)
        for _ in range(int(rng.uniform(120, 320))):
            a += rng.normal(0, 0.35)
            x, y = x + math.cos(a) * 1.5, y + math.sin(a) * 1.5
            cr[int(y) % n, int(x) % n] = 1.0
    v -= 0.10 * cr
    # oil patches: soft darker blotches
    oil = np.clip(pnoise(n, n, 2.2, 2.2, 15) - 1.2, 0, None)
    v -= 0.10 * oil
    base = np.array([60, 61, 63], np.float32)
    img = base[None, None, :] * v[..., None]
    return np.clip(img, 0, 255).astype(np.uint8)


def ply(n=1024):
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    warp = pnoise(n, n, 2.0, 1.5, 21) * 18
    fig = pnoise(n, n, 2.5, 1.2, 22)
    grain = np.sin((yy + warp) / n * 2 * math.pi * 70 + fig * 1.2)
    grain2 = pnoise(n, n, 120.0, 2.0, 23)                # fine streaks along x
    v = 1 + 0.035 * grain + 0.05 * grain2 + 0.05 * pnoise(n, n, 4.0, 2.0, 24)
    rng = np.random.default_rng(25)
    col = np.ones((n, n, 3), np.float32) * np.array([216, 188, 148], np.float32)[None, None, :]
    # oval patch plugs, a slightly different tone with a thin outline
    for _ in range(5):
        cx, cy = rng.uniform(0, n, 2)
        a, b = rng.uniform(26, 44), rng.uniform(11, 17)
        for ox in (-n, 0, n):
            for oy in (-n, 0, n):
                d = ((xx - cx - ox) / a) ** 2 + ((yy - cy - oy) / b) ** 2
                inside = d < 1
                ring = np.abs(d - 1) < 0.07
                v = np.where(inside, v * 1.03, v)
                v = np.where(ring, v * 0.86, v)
    img = col * v[..., None]
    return np.clip(img, 0, 255).astype(np.uint8)


def wear(n=1024):
    fine = pnoise(n, n, 300.0, 300.0, 31)
    mid = pnoise(n, n, 40.0, 40.0, 32)
    scuff = pnoise(n, n, 6.0, 14.0, 33)
    a = np.clip((fine - 1.3) * 0.9, 0, 1) + np.clip((mid - 1.6) * 0.7, 0, 1) + np.clip((scuff - 1.4) * 0.35, 0, 0.5)
    a = np.clip(a, 0, 1)
    img = np.zeros((n, n, 4), np.uint8)
    img[..., :3] = 255
    img[..., 3] = (a * 255).astype(np.uint8)
    return img


MAKERS = {"concrete.png": (concrete, "RGB"), "ply.png": (ply, "RGB"), "wear.png": (wear, "RGBA")}


def make(force=False, names=None):
    for name, (fn, mode) in MAKERS.items():
        if names and name not in names:
            continue
        if force or not (PREP / name).exists():
            _save(fn(), name, mode)


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    make("--force" in sys.argv, [a if a.endswith(".png") else a + ".png" for a in args] or None)
    for name in MAKERS:
        print(PREP / name)
