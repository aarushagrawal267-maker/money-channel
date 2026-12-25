"""The textures of this film: THE LANTERN GARDEN. A raked-gravel garden at night under a cool moon, seen from above.
scene.py draws the stepping stones, the lanterns, their light, the bamboo, the footprints and every word; this file
makes the seamless textures they sit on (tiled with drawImageRect, never an image shader).

Writes (once; --force redoes it) into assets/prep/:
  raked.png    raked gravel: fine grooves running down the board (along the paths), each groove a little hand-wobbly,
               granules catching the moonlight. 1024 px = 2048 world px, seamless.
  gravel.png   the same gravel smoothed flat (no grooves): under the raked rings around the rocks. Same scale.
  granite.png  speckled dark granite for the stepping stones, rocks and the stone lantern. 512 px = 1024 world px.
  moss.png     dark velvet moss at night. 512 px = 1024 world px.
  cedar.png    weathered cedar boards (the garden sign), grain running across. 1024 x 512 px = 2048 x 1024 world px.

    python3 films/126_term_vs_whole/make_board.py [--force] [name ...]
"""
import pathlib
import sys

import numpy as np
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

RAKED_W = 2048.0         # world px of one gravel tile
GRANITE_W = 1024.0
MOSS_W = 1024.0
CEDAR_W = 2048.0


def pnoise(h, w, sy, sx, seed):
    """Periodic (tileable) noise, unit std: sy / sx = cut-off in cycles across the tile (anisotropic)."""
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


def granules(n, seed):
    """Gravel granules: a field of small rounded bumps (periodic), unit-ish range."""
    rng = np.random.default_rng(seed)
    g = np.zeros((n, n), np.float32)
    yy, xx = np.mgrid[-3:4, -3:4]
    for r, count, amp in ((2.6, 26000, 1.0), (1.6, 40000, 0.6)):
        ker = np.exp(-(xx ** 2 + yy ** 2) / (2 * (r / 2) ** 2)).astype(np.float32)
        ys = rng.integers(0, n, count)
        xs = rng.integers(0, n, count)
        a = rng.uniform(0.3, 1.0, count).astype(np.float32) * amp
        for dy in range(7):
            for dx in range(7):
                np.add.at(g, ((ys + dy - 3) % n, (xs + dx - 3) % n), a * ker[dy, dx])
    g -= g.mean()
    return g / (g.std() + 1e-9)


def shade(h, light=(-0.55, -0.8), k=1.0):
    """Lambert-ish shading of a periodic height field, light from the upper left (the moon)."""
    gx = (np.roll(h, -1, 1) - np.roll(h, 1, 1)) * 0.5
    gy = (np.roll(h, -1, 0) - np.roll(h, 1, 0)) * 0.5
    return -(gx * light[0] + gy * light[1]) * k


def make_raked(n=1024, grooves=32):
    xs = np.arange(n, dtype=np.float32)[None, :]
    ys = np.arange(n, dtype=np.float32)[:, None]
    wob = pnoise(n, n, 2.0, 1.2, 11) * 2.2 + pnoise(n, n, 9.0, 3.0, 12) * 0.6      # hand-raked wobble (px)
    ph = 2 * np.pi * (xs + wob) * grooves / n
    groove = np.cos(ph)                                   # ridges at +1
    groove = np.sign(groove) * np.abs(groove) ** 0.7
    dep = 0.75 + 0.25 * pnoise(n, n, 6.0, 6.0, 13)        # grooves a little deeper here and there
    g = granules(n, 21)
    h = groove * 2.6 * dep + g * 0.85
    s = shade(h, k=0.68)
    tone = 0.92 + 0.08 * pnoise(n, n, 5.0, 5.0, 14)
    lum = np.clip((0.64 + s * 0.58 + groove * 0.11) * tone, 0.15, 1.7)
    base = np.array([62, 69, 84], np.float32)
    img = base[None, None, :] * lum[..., None]
    rng = np.random.default_rng(15)
    spk = (rng.random((n, n)) > 0.9965) & (g > 0.4)
    img[spk] = img[spk] * 1.0 + np.array([62, 64, 70], np.float32)
    return _save(np.clip(img, 0, 255).astype(np.uint8), "raked.png")


def make_gravel(n=1024):
    g = granules(n, 31)
    s = shade(g, k=0.7)
    tone = 0.92 + 0.08 * pnoise(n, n, 5.0, 5.0, 32)
    lum = np.clip((0.66 + s * 0.6) * tone, 0.15, 1.6)
    base = np.array([62, 69, 84], np.float32)
    img = base[None, None, :] * lum[..., None]
    rng = np.random.default_rng(33)
    spk = (rng.random((n, n)) > 0.9965) & (g > 0.4)
    img[spk] = img[spk] + np.array([62, 64, 70], np.float32)
    return _save(np.clip(img, 0, 255).astype(np.uint8), "gravel.png")


def make_granite(n=512):
    a = pnoise(n, n, 40.0, 40.0, 41) * 0.5 + pnoise(n, n, 10.0, 10.0, 42) * 0.35 + pnoise(n, n, 3.0, 3.0, 43) * 0.3
    rng = np.random.default_rng(44)
    spk = rng.random((n, n))
    lum = 0.78 + 0.11 * a
    img = np.stack([lum * 92, lum * 94, lum * 100], -1)
    dark = spk > 0.955
    light = spk < 0.03
    img[dark] *= 0.55
    img[light] = img[light] * 1.28 + 14
    h = a + (spk > 0.955) * -0.4
    img *= (1 + shade(h, k=0.25))[..., None]
    return _save(np.clip(img, 0, 255).astype(np.uint8), "granite.png")


def make_moss(n=512):
    a = pnoise(n, n, 60.0, 60.0, 51) * 0.5 + pnoise(n, n, 14.0, 14.0, 52) * 0.5 + pnoise(n, n, 4.0, 4.0, 53) * 0.4
    lum = np.clip(0.75 + 0.2 * a, 0.3, 1.3)
    img = np.stack([lum * 40, lum * 66, lum * 44], -1)
    img *= (1 + shade(a, k=0.5))[..., None]
    return _save(np.clip(img, 0, 255).astype(np.uint8), "moss.png")


def make_cedar(w=1024, h=512):
    """Boards run across (grain along x); 4 boards per tile with dark joints."""
    grain = pnoise(h, w, 90.0, 2.0, 61) * 0.6 + pnoise(h, w, 30.0, 1.0, 62) * 0.4 + pnoise(h, w, 8.0, 8.0, 63) * 0.2
    lum = 0.8 + 0.16 * grain
    ys = np.arange(h)[:, None]
    board = (ys // (h // 4)) % 4
    lum = lum * (0.93 + 0.05 * np.array([0.0, 0.8, 0.3, 1.0])[board])
    joint = (ys % (h // 4) < 3) | (ys % (h // 4) > h // 4 - 3)
    lum = np.where(joint, lum * 0.35, lum)
    img = np.stack([lum * 82, lum * 60, lum * 44], -1)
    return _save(np.clip(img, 0, 255).astype(np.uint8), "cedar.png")


def make(force=False):
    jobs = {"raked.png": make_raked, "gravel.png": make_gravel, "granite.png": make_granite, "moss.png": make_moss,
            "cedar.png": make_cedar}
    out = []
    for name, fn in jobs.items():
        p = PREP / name
        out.append(p if (p.exists() and not force) else fn())
    return out


if __name__ == "__main__":
    only = [a for a in sys.argv[1:] if not a.startswith("--")]
    if only:
        for name in only:
            print(globals()["make_" + name]())
    else:
        for p in make(force="--force" in sys.argv):
            print(p)
