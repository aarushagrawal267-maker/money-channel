"""The textures of this film: THE INKING TABLE. scene.py draws the art boards (rulings, panels, Ben-Day dots, boxes,
lettering), the lamp, the ink pots and every word; this file makes the surfaces (all tiled or placed with
drawImageRect, never an image shader).

Writes (once; --force redoes it) into assets/prep/:
  table.png   the drafting table (RGB, seamless): black-stained pine, long grain running across, a few dried India-ink
              spatters and worn, lighter scuffs. 1024 px = TABLE_W world px.
  bristol.png Bristol board (RGB, seamless): a smooth warm white with a faint plate-finish tooth. 512 px = BRISTOL_W.
  dots.png    one Ben-Day screen (RGBA, seamless): white dots on transparent, rows offset half a pitch (a 45-degree
              screen), 8 dots across the tile. scene.py tints it with a colour filter. 256 px = DOT_TILE world px.
  inkwear.png printing wear (RGBA, seamless): alpha = where a printed flat colour or ink missed the paper (fine
              speckle). 512 px = WEAR_W world px.

    python3 films/141_marvel_bankrupt_to_4b/make_board.py [--force] [name ...]
"""
import pathlib
import sys

import numpy as np
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

TABLE_W = 5200.0                 # world px per table tile
BRISTOL_W = 1800.0
DOT_TILE = 720.0                 # 8 dots across: a 90 world px screen pitch
WEAR_W = 1300.0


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


def table(n=1024):
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    # long grain across the board: noise stretched along x, warped a little so the lines wander
    warp = pnoise(n, n, 3.0, 2.0, 1) * 14.0
    grain = np.sin((yy + warp) / n * 2 * np.pi * 46.0) * 0.5 + 0.5
    grain2 = pnoise(n, n, 120.0, 3.0, 2)
    fine = pnoise(n, n, 300.0, 40.0, 3)
    mott = pnoise(n, n, 5.0, 5.0, 4)
    base = np.array([28, 22, 19], np.float32)
    k = 1 + 0.16 * (grain - 0.5) + 0.09 * grain2 + 0.05 * fine + 0.08 * mott
    img = base[None, None, :] * k[..., None]
    # board joints: two planks per tile
    joint = (np.abs((yy % (n / 2)) - 2) < 2.0).astype(np.float32)
    img *= (1 - 0.5 * joint)[..., None]
    # worn scuffs (lighter, warm) and dried ink spatters (black, glossy rim)
    rng = np.random.default_rng(7)
    scuff = np.clip(pnoise(n, n, 10.0, 30.0, 5) - 1.6, 0, None)
    img += (scuff * 18)[..., None] * np.array([1.0, 0.8, 0.6], np.float32)[None, None, :]
    for _ in range(26):
        cx, cy = rng.uniform(0, n, 2)
        r = rng.uniform(2.0, 9.0)
        for _ in range(int(rng.integers(1, 7))):
            ox, oy = rng.normal(0, r * 2.2, 2)
            rr = r * rng.uniform(0.3, 1.0)
            dx = (xx - (cx + ox) + n / 2) % n - n / 2
            dy = (yy - (cy + oy) + n / 2) % n - n / 2
            d = np.sqrt(dx * dx + dy * dy)
            m = np.clip(rr + 0.8 - d, 0, 1)
            img *= (1 - 0.75 * m)[..., None]
            rim = np.clip(1 - np.abs(d - rr * 0.6) / 1.2, 0, 1) * m
            img += (rim * 10)[..., None]
    return np.clip(img, 0, 255).astype(np.uint8)


def bristol(n=512):
    tooth = pnoise(n, n, 200.0, 200.0, 11)
    mott = pnoise(n, n, 6.0, 6.0, 12)
    v = 0.006 * tooth + 0.007 * mott
    base = np.array([247, 244, 234], np.float32)
    img = base[None, None, :] * (1 + v)[..., None]
    return np.clip(img, 0, 255).astype(np.uint8)


def dots(n=256, per=8, r_frac=0.36):
    """White dots on transparent, a 45-degree screen: rows of `per` dots, every other row shifted half a pitch."""
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32) + 0.5
    p = n / per
    a = np.zeros((n, n), np.float32)
    for row_shift in (0.0, 0.5):
        gy = (yy / p - row_shift * 1.0) % 1.0          # rows every p/2? keep square cells, offset grid on half rows
        gx = (xx / p - row_shift) % 1.0
        dy = (gy - 0.5) * p
        dx = (gx - 0.5) * p
        d = np.sqrt(dx * dx + dy * dy)
        a = np.maximum(a, np.clip(r_frac * p * 0.72 + 0.7 - d, 0, 1))
    out = np.zeros((n, n, 4), np.float32)
    out[..., :3] = 255
    out[..., 3] = a * 255
    return np.clip(out, 0, 255).astype(np.uint8)


def inkwear(n=512):
    rng = np.random.default_rng(21)
    sp = rng.random((n, n)) ** 16
    sm = pnoise(n, n, 140.0, 140.0, 22)
    a = np.clip(sp * 1.1 + 0.05 * np.clip(sm, 0, None), 0, 1)
    out = np.zeros((n, n, 4), np.float32)
    out[..., :3] = 255
    out[..., 3] = a * 255
    return np.clip(out, 0, 255).astype(np.uint8)


MAKERS = {"table.png": (table, "RGB"), "bristol.png": (bristol, "RGB"), "dots.png": (dots, "RGBA"),
          "inkwear.png": (inkwear, "RGBA")}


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
