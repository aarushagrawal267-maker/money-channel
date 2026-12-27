"""The textures of this film: THE POOL AFTER CLOSING. scene.py draws the deck, the coping, the water, the floor
mosaic lettering, the kickboards, the lane rope, the toy cars and every word; this file makes the surfaces (all tiled
with drawImageRect, never an image shader).

Writes (once; --force redoes it) into assets/prep/:
  deck.png     the pool deck (RGB, seamless): 8 x 8 cream anti-slip ceramic tiles, each a little different in tone,
               grey grout, speckle, faint drying wet patches. 2048 px = DECK_W world px.
  floor.png    the pool floor (RGB, seamless): 16 x 16 small white glazed mosaic tiles with blue-grey grout, the glaze
               uneven. 1024 px = FLOOR_W world px (one floor tile = FLOOR_W / 16 world px).
  caustic.png  light caustics of a rippling surface (RGBA, seamless, white, alpha = light): the bright network
               of lines the water throws on the floor. 1024 px = CAUSTIC_W world px.
  ink.png      paint / marker wear (RGBA, seamless, alpha = where the ink did NOT take): used with kDstOut.
               1024 px = INK_W world px.
  foam.png     closed-cell foam of a kickboard (RGB, seamless, grey around 128): multiplied over the board's colour.
               1024 px = FOAM_W world px.
  enamel.png   white vitreous enamel of the rules sign (RGB, seamless): faint orange peel, a few chips to black
               steel. 1024 px = ENAMEL_W world px.

    python3 films/152_negative_equity_car_loan/make_board.py [--force] [name ...]
"""
import pathlib
import sys

import numpy as np
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

DECK_W = 2400.0                 # 8 deck tiles of 300 world px
FLOOR_W = 1024.0                # 16 floor tiles of 64 world px
FLOOR_TILE = FLOOR_W / 16
CAUSTIC_W = 1500.0
INK_W = 900.0
FOAM_W = 700.0
ENAMEL_W = 1800.0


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


def _tiles(n, k, grout, seed, base, jitter, grout_rgb, bevel=0.0):
    """k x k square tiles over an n px seamless texture: per-tile tone, grout lines, a soft bevel."""
    rng = np.random.default_rng(seed)
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    p = n / k
    tx, ty = (xx // p).astype(int), (yy // p).astype(int)
    tone = rng.normal(0, jitter, (k, k)).astype(np.float32)
    v = tone[ty % k, tx % k]
    fx, fy = (xx % p) / p, (yy % p) / p
    edge = np.minimum(np.minimum(fx, 1 - fx), np.minimum(fy, 1 - fy)) * p      # px from the tile's edge
    g = np.clip(1 - (edge - grout / 2) / 1.2, 0, 1)                             # 1 in the grout
    rgb = np.array(base, np.float32)[None, None] * (1 + v[..., None])
    if bevel:
        b = np.clip(1 - (edge - grout / 2) / (p * 0.08), 0, 1) * (1 - g)
        light = np.where((fx < 0.5) & (fy < 0.5), 1.0, -1.0) * 0 + (fy < fx) * 1.0 - 0.5
        rgb *= (1 - bevel * b * (0.6 + 0.4 * light))[..., None]
    rgb = rgb * (1 - g[..., None]) + np.array(grout_rgb, np.float32)[None, None] * g[..., None]
    return rgb, g


def deck(n=2048):
    rng = np.random.default_rng(11)
    rgb, g = _tiles(n, 8, 14.0, 12, (214, 204, 182), 0.025, (128, 122, 110), bevel=0.0)
    cloud = pnoise(n, n, 5.0, 5.0, 13)
    fine = pnoise(n, n, 520.0, 520.0, 14)
    rgb *= (1 + 0.03 * cloud + 0.035 * fine)[..., None]
    speck = rng.random((n, n)) ** 30
    rgb *= (1 - 0.35 * np.clip(speck * 6, 0, 1))[..., None]                     # anti-slip grit
    wet = np.clip(pnoise(n, n, 5.0, 5.0, 15) - 1.2, 0, None)
    rgb *= (1 - 0.04 * np.clip(wet * 1.5, 0, 1))[..., None]                     # drying wet patches, darker
    rgb += rng.normal(0, 1.4, (n, n, 1))
    return _save(np.clip(rgb, 0, 255).astype(np.uint8), "deck.png", "RGB")


def floor(n=1024):
    rng = np.random.default_rng(21)
    rgb, g = _tiles(n, 16, 7.0, 22, (236, 240, 238), 0.03, (150, 170, 178), bevel=0.18)
    glaze = pnoise(n, n, 90.0, 90.0, 23)
    rgb *= (1 + 0.025 * glaze)[..., None]
    rgb += rng.normal(0, 1.2, (n, n, 1))
    return _save(np.clip(rgb, 0, 255).astype(np.uint8), "floor.png", "RGB")


def caustic(n=1024, pts=90):
    """Worley F2 - F1 on a torus: bright, thin lines where two cells meet, like light focused by surface waves."""
    rng = np.random.default_rng(31)
    P = rng.random((pts, 2)).astype(np.float32) * n
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    warp_x = pnoise(n, n, 6.0, 6.0, 32) * n * 0.012
    warp_y = pnoise(n, n, 6.0, 6.0, 33) * n * 0.012
    X, Y = xx + warp_x, yy + warp_y
    f1 = np.full((n, n), 1e9, np.float32)
    f2 = np.full((n, n), 1e9, np.float32)
    for px, py in P:
        dx = np.abs(X - px); dx = np.minimum(dx, n - dx)
        dy = np.abs(Y - py); dy = np.minimum(dy, n - dy)
        d = np.sqrt(dx * dx + dy * dy)
        f2 = np.where(d < f1, f1, np.minimum(f2, d))
        f1 = np.minimum(f1, d)
    e = f2 - f1
    line = np.exp(-e / (n * 0.010)) ** 1.6
    knot = np.exp(-e / (n * 0.004))
    a = np.clip(0.75 * line + 0.5 * knot, 0, 1) * (0.75 + 0.25 * np.clip(pnoise(n, n, 4.0, 4.0, 34), -1, 1))
    img = np.zeros((n, n, 4), np.uint8)
    img[..., :3] = 255
    img[..., 3] = (np.clip(a, 0, 1) * 255).astype(np.uint8)
    return _save(img, "caustic.png", "RGBA")


def ink(n=1024):
    rng = np.random.default_rng(41)
    sp = (rng.random((n, n)) ** 16).astype(np.float32)
    sp = np.clip(sp * 4.0, 0, 1)
    voids = np.clip(pnoise(n, n, 70.0, 70.0, 42) - 2.1, 0, 1) * 2.0
    press = np.clip(pnoise(n, n, 5.0, 5.0, 43) - 1.1, 0, 1) * 0.35
    a = np.clip(sp + voids + press, 0, 1)
    img = np.zeros((n, n, 4), np.uint8)
    img[..., :3] = 255
    img[..., 3] = (a * 255).astype(np.uint8)
    return _save(img, "ink.png", "RGBA")


def foam(n=1024):
    rng = np.random.default_rng(51)
    cells = pnoise(n, n, 160.0, 160.0, 52)
    pores = (rng.random((n, n)) ** 40) * 0.9
    v = 128 * (1 + 0.04 * cells - 0.25 * np.clip(pores * 5, 0, 1)) + rng.normal(0, 1.5, (n, n))
    rgb = np.repeat(np.clip(v, 0, 255)[..., None], 3, axis=2)
    return _save(rgb.astype(np.uint8), "foam.png", "RGB")


def enamel(n=1024):
    rng = np.random.default_rng(61)
    peel = pnoise(n, n, 60.0, 60.0, 62)
    cloud = pnoise(n, n, 3.0, 3.0, 63)
    v = 1 + 0.012 * peel + 0.02 * cloud
    rgb = np.array([240, 240, 234], np.float32)[None, None] * v[..., None]
    chip = np.clip(pnoise(n, n, 30.0, 30.0, 64) - 3.5, 0, None)
    k = np.clip(chip * 5, 0, 1)[..., None]
    rgb = rgb * (1 - k) + k * np.array([34, 34, 38], np.float32)
    rgb += rng.normal(0, 0.8, (n, n, 1))
    return _save(np.clip(rgb, 0, 255).astype(np.uint8), "enamel.png", "RGB")


MAKERS = {"deck.png": deck, "floor.png": floor, "caustic.png": caustic, "ink.png": ink, "foam.png": foam,
          "enamel.png": enamel}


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
