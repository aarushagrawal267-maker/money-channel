"""The textures of this film: THE LECTURE THEATRE AFTER CLASS. scene.py draws the triple sliding chalkboard, its oak
frame and rails, the aluminium chalk trays, the clock and every chalk mark; this file makes the surfaces (all tiled or
placed with drawImageRect, never an image shader).

Writes (once; --force redoes it) into assets/prep/:
  concrete.png  board-formed concrete (RGB, seamless): horizontal plank imprints (each plank its own tone, a soft
                grain, a crisp joint line), form-tie holes in a regular grid, faint water stains. 1024 px = CONC_W.
  slate.png     the chalkboard (RGB, seamless): deep green-black slate, a fine grain, cloudy residue of old chalk and
                broad, low-contrast eraser swirls (arcs only: nothing that reads as writing). 1024 px = SLATE_W.
  oak.png       honey oak (RGB, seamless across): long grain running along x, a few darker flecks. 1024 x 256 px.
  chalk.png     chalk porosity (RGBA, seamless): alpha = where the stick skipped the slate (fine speckle plus short
                streaks along the stroke). 512 px = CHALK_W world px.

    python3 films/145_tax_bracket_myth/make_board.py [--force] [name ...]
"""
import pathlib
import sys

import numpy as np
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

CONC_W = 4800.0                 # world px per concrete tile (8 planks of 600)
SLATE_W = 5200.0
OAK_W = 2400.0                  # world px per oak tile (across); 1024 x 256 px
CHALK_W = 1000.0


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
    planks = 8
    ph = n / planks
    k = np.floor(yy / ph).astype(int)
    rng = np.random.default_rng(3)
    tone = rng.uniform(-0.06, 0.06, planks)[k]                       # each plank poured against its own board
    grain = pnoise(n, n, 260.0, 10.0, 4)                              # the timber grain printed into the face
    mott = pnoise(n, n, 5.0, 5.0, 5)
    fine = pnoise(n, n, 180.0, 180.0, 6)
    v = 1 + tone + 0.035 * grain + 0.07 * mott + 0.05 * fine
    py = yy - k * ph
    joint = np.exp(-((py - 1.5) / 1.6) ** 2) + np.exp(-((py - ph + 1.5) / 1.6) ** 2)
    v *= 1 - 0.22 * joint                                             # the joint between two boards
    v *= 1 + 0.05 * np.exp(-((py - 5) / 3) ** 2)                      # a lit lip just below it
    # form-tie holes: two per plank pair, staggered
    for j in range(planks // 2):
        cy = (2 * j + 1) * ph
        for cx in (n * 0.25, n * 0.75):
            d = np.hypot(xx - cx, yy - cy)
            v *= 1 - 0.45 * np.exp(-(d / 7.5) ** 4)
            v *= 1 + 0.08 * np.exp(-((d - 11) / 3) ** 2)
    # faint vertical water stains
    st = np.clip(pnoise(n, n, 1.5, 40.0, 7), 0, None)
    v *= 1 - 0.05 * st
    base = np.array([116, 114, 108], np.float32)
    img = base[None, None, :] * v[..., None]
    return np.clip(img, 0, 255).astype(np.uint8)


def slate(n=1024):
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    fine = pnoise(n, n, 300.0, 300.0, 11)
    cloud = pnoise(n, n, 3.0, 4.0, 12)
    haze = np.clip(pnoise(n, n, 6.0, 9.0, 13), 0, None)              # residue of old chalk
    v = 0.020 * fine + 0.05 * cloud
    # eraser swirls: broad arcs of lifted chalk, very faint (arcs only, never strokes that could read as letters)
    rng = np.random.default_rng(14)
    sw = np.zeros((n, n), np.float32)
    for i in range(9):
        cx, cy = rng.uniform(0, n, 2)
        r = rng.uniform(n * 0.12, n * 0.3)
        a0 = rng.uniform(0, 2 * np.pi)
        span = rng.uniform(1.2, 2.6)
        w = rng.uniform(18, 40)
        for ox in (-n, 0, n):
            for oy in (-n, 0, n):
                dx, dy = xx - cx - ox, yy - cy - oy
                d = np.hypot(dx, dy)
                ang = (np.arctan2(dy, dx) - a0) % (2 * np.pi)
                on = (ang < span).astype(np.float32) * np.sin(np.clip(ang / span, 0, 1) * np.pi)
                sw += on * np.exp(-((d - r) / w) ** 2)
    sw *= 0.6 + 0.4 * np.clip(pnoise(n, n, 60.0, 60.0, 15), -1, 1)
    base = np.array([27, 35, 32], np.float32)
    img = base[None, None, :] * (1 + v)[..., None]
    img += (haze * 5.5 + sw * 7.0)[..., None] * np.array([1.0, 1.0, 0.96], np.float32)
    return np.clip(img, 0, 255).astype(np.uint8)


def oak(w=1024, h=256):
    grain = pnoise(h, w, 40.0, 2.5, 21)
    fine = pnoise(h, w, 120.0, 8.0, 22)
    ray = np.clip(pnoise(h, w, 30.0, 60.0, 23), 1.6, None) - 1.6       # medullary flecks
    v = 1 + 0.07 * grain + 0.04 * fine - 0.25 * ray
    base = np.array([168, 120, 68], np.float32)
    img = base[None, None, :] * v[..., None]
    return np.clip(img, 0, 255).astype(np.uint8)


def chalk(n=512):
    rng = np.random.default_rng(31)
    sp = rng.random((n, n)) ** 9                                       # fine skipped specks
    streak = np.clip(pnoise(n, n, 70.0, 6.0, 32), 0, None)             # short streaks along the stroke
    sm = np.clip(pnoise(n, n, 30.0, 30.0, 33), 0, None)
    a = np.clip(sp * 1.4 + 0.22 * streak + 0.10 * sm, 0, 1)
    out = np.zeros((n, n, 4), np.float32)
    out[..., :3] = 255
    out[..., 3] = a * 255
    return np.clip(out, 0, 255).astype(np.uint8)


MAKERS = {"concrete.png": (concrete, "RGB"), "slate.png": (slate, "RGB"), "oak.png": (oak, "RGB"),
          "chalk.png": (chalk, "RGBA")}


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
