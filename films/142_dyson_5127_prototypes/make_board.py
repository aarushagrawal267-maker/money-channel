"""The textures of this film: THE CARDBOARD SHED. scene.py draws the cardboard sheets' shapes, the gaffer tape, the
marker drawings, the lamp and every word; this file makes the surfaces (all tiled with drawImageRect, never an image
shader).

Writes (once; --force redoes it) into assets/prep/:
  wall.png   the shed wall (RGB, seamless): dark corrugated iron, ribs running up and down (8 ribs a tile, lit from
             above-left so each rib has a bright crest and a dark trough), old grey paint worn to galvanised spangle,
             rust bleeding down from a few nail holes. 1024 px = WALL_W world px.
  kraft.png  kraft corrugated cardboard (RGB, seamless): warm brown fibre with the flutes showing through as faint
             vertical bands, a few darker fibre flecks. 512 px = KRAFT_W world px.
  tape.png   silver gaffer (duct) tape (RGB, seamless across its length): cloth weave under a grey-silver film, a soft
             sheen band along the middle. 512 x 128 px = TAPE_W world px long (scene.py stretches it to the strip's
             width).
  grime.png  marker / dirt smudges (RGBA, seamless): soft dark patches and finger smears to knock over the cardboard.
             512 px = GRIME_W world px.

    python3 films/142_dyson_5127_prototypes/make_board.py [--force] [name ...]
"""
import pathlib
import sys

import numpy as np
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

WALL_W = 2600.0                  # world px per wall tile (8 ribs: a 325 world px rib pitch)
KRAFT_W = 1500.0
TAPE_W = 1100.0
GRIME_W = 2400.0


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


def wall(n=1024, ribs=8):
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    ph = xx / n * ribs * 2 * np.pi
    # corrugation profile: light from the upper left -> the slope facing left is lit
    slope = np.cos(ph)                                  # derivative of the rib profile
    crest = np.clip(np.sin(ph), 0, 1) ** 6              # a thin bright line along each crest
    light = 0.62 + 0.3 * slope + 0.25 * crest
    # paint worn to metal: mottled patches
    wear = np.clip(pnoise(n, n, 6.0, 9.0, 1) * 0.8 + pnoise(n, n, 30.0, 30.0, 2) * 0.35 - 0.2, 0, 1.4)
    paint = np.array([46, 52, 50], np.float32)          # old green-grey paint
    metal = np.array([92, 96, 98], np.float32)          # dull galvanised steel
    spangle = pnoise(n, n, 90.0, 90.0, 3)
    base = paint[None, None, :] * (1 - np.clip(wear, 0, 1)[..., None] * 0.7) + \
        metal[None, None, :] * (np.clip(wear, 0, 1)[..., None] * 0.7) * (1 + 0.08 * spangle)[..., None]
    img = base * light[..., None]
    # rust: from a few nail holes on the purlin lines (y = n/4, 3n/4), bleeding down, darker at the source
    rng = np.random.default_rng(5)
    rust = np.zeros((n, n), np.float32)
    for yl in (n * 0.25, n * 0.75):
        for _ in range(5):
            r = int(rng.integers(0, ribs))
            x0 = (r + 0.25) / ribs * n                  # nails go through the crests
            dx = (xx - x0 + n / 2) % n - n / 2
            dy = (yy - yl) % n
            streak = np.exp(-(dx / rng.uniform(5, 14)) ** 2) * np.exp(-dy / rng.uniform(90, 300)) * (dy < n * 0.55)
            rust = np.maximum(rust, streak * rng.uniform(0.5, 1.0))
            hole = np.exp(-((dx / 3.5) ** 2 + (((yy - yl + n / 2) % n - n / 2) / 3.5) ** 2))
            img *= (1 - 0.7 * hole)[..., None]
    rust *= np.clip(0.7 + 0.5 * pnoise(n, n, 40.0, 12.0, 6), 0, 1.3)
    rcol = np.array([120, 62, 30], np.float32)
    img = img * (1 - 0.6 * rust[..., None]) + rcol[None, None, :] * (0.6 * rust[..., None]) * light[..., None]
    # purlin rows: a faint horizontal line of screw heads' shadow
    img *= (1 - 0.08 * np.exp(-((yy % (n / 2)) - n / 4) ** 2 / 30.0))[..., None]
    grime = pnoise(n, n, 4.0, 4.0, 7)
    img *= (1 + 0.07 * grime)[..., None]
    return np.clip(img, 0, 255).astype(np.uint8)


def kraft(n=512, flutes=12):
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    fib = pnoise(n, n, 160.0, 90.0, 11)
    fib2 = pnoise(n, n, 40.0, 14.0, 12)
    mott = pnoise(n, n, 5.0, 5.0, 13)
    band = np.sin(xx / n * flutes * 2 * np.pi) * 0.5 + 0.5      # flutes under the liner
    k = 1 + 0.03 * fib + 0.025 * fib2 + 0.022 * mott + 0.03 * (band - 0.5)
    base = np.array([198, 155, 105], np.float32)
    img = base[None, None, :] * k[..., None]
    rng = np.random.default_rng(14)
    fl = rng.random((n, n)) ** 40
    img *= (1 - 0.35 * np.clip(fl * 3, 0, 1))[..., None]
    return np.clip(img, 0, 255).astype(np.uint8)


def tape(w=512, h=128):
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    weave = (np.sin(xx / w * 64 * 2 * np.pi) * np.sin(yy / h * 16 * 2 * np.pi)) * 0.5
    noise = pnoise(h, w, 60.0, 120.0, 21)
    sheen = np.exp(-((yy / h - 0.42) / 0.22) ** 2)
    v = 150 + 10 * weave + 6 * noise + 50 * sheen
    img = np.stack([v * 0.97, v * 0.99, v * 1.02], -1)
    edge = np.clip(1 - np.minimum(yy, h - 1 - yy) / 6.0, 0, 1)
    img *= (1 - 0.25 * edge)[..., None]
    return np.clip(img, 0, 255).astype(np.uint8)


def grime(n=512):
    a = np.clip(pnoise(n, n, 5.0, 7.0, 31) * 0.5 + pnoise(n, n, 18.0, 18.0, 32) * 0.25 - 0.45, 0, 1)
    out = np.zeros((n, n, 4), np.float32)
    out[..., :3] = (40, 28, 18)
    out[..., 3] = a * 255
    return np.clip(out, 0, 255).astype(np.uint8)


MAKERS = {"wall.png": (wall, "RGB"), "kraft.png": (kraft, "RGB"), "tape.png": (tape, "RGB"),
          "grime.png": (grime, "RGBA")}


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
