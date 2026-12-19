"""The board of this film: KRAFT CARTON. The brown face of a corrugated dispatch carton (the box a dairy's packs
travel in from the plant to the shop): kraft liner with its fibres and flecks, the flutes of the corrugated sheet
inside showing through as soft vertical ridges, and a faint mottle where the liner took the glue unevenly.
Everything printed on it is carton ink (near-black, a deep green, a flexo red); labels are white paper stuck on
with brown packing tape.

Made once into assets/prep/kraft.png: a seamless 1024 px tile (2458 world px at the engine's board tile), so a
flute ridge comes every 32 texture px (about 77 world px).

    python3 films/098_amul/make_board.py [--force]
"""
import pathlib
import sys

import numpy as np
from PIL import Image, ImageFilter

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE / "assets" / "prep" / "kraft.png"
SKILL = HERE.parents[1] / ".claude" / "skills" / "cinematic-film" / "scripts"
BASE = np.array([186, 146, 101], np.float32)       # kraft liner
FLUTE = 32                                         # texture px per flute ridge (1024 / 32 = 32 ridges per tile)


def make(size=1024, force=False):
    if OUT.exists() and not force:
        return OUT
    sys.path.insert(0, str(SKILL))
    from prep_assets import tile_noise
    rng = np.random.default_rng(98)
    yy, xx = np.mgrid[0:size, 0:size].astype(np.float32)
    # low mottle (glue, light) + mid fibre clouds + fine grain
    mottle = 0.55 * tile_noise(size, 5, 981) + 0.45 * tile_noise(size, 11, 982)
    cloud = tile_noise(size, 45, 983)
    fine = tile_noise(size, 260, 984)
    v = 0.028 * mottle + 0.012 * cloud + 0.022 * fine
    # flutes: soft ridges, a touch lighter on the crest and darker in the trough (light from the upper left)
    ph = (xx % FLUTE) / FLUTE * 2 * np.pi
    wob = 0.6 * tile_noise(size, 3, 985)                      # flutes are never perfectly even
    ridge = np.sin(ph + wob) * 0.045 + np.sin(2 * (ph + wob)) * 0.012
    v += ridge * (0.75 + 0.25 * cloud.clip(-1, 1))
    # fibres: short streaks, mostly along the machine direction (vertical), dark and light
    fib = np.zeros((size, size), np.float32)
    for _ in range(5200):
        x0, y0 = rng.uniform(0, size, 2)
        L = rng.uniform(6, 30)
        ang = np.pi / 2 + rng.normal(0, 0.35)
        dx, dy = np.cos(ang) * L, np.sin(ang) * L
        s = rng.choice([-1.0, 1.0], p=[0.62, 0.38]) * rng.uniform(0.25, 0.9)
        for k in np.linspace(0, 1, int(L) + 1):
            fib[int(y0 + dy * k) % size, int(x0 + dx * k) % size] += s
    fib = np.asarray(Image.fromarray(((fib.clip(-1, 1) + 1) * 127.5).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6)),
                     np.float32) / 127.5 - 1
    v += 0.16 * fib
    # flecks: a few dark specks of bark, a few pale ones
    sp = rng.random((size, size))
    fl = (sp > 0.9993).astype(np.float32) * -1.0 + (sp < 0.0003).astype(np.float32) * 0.6
    fl = np.asarray(Image.fromarray(((fl + 1) * 127.5).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.0)), np.float32) / 127.5 - 1
    v += 0.35 * fl
    img = BASE[None, None, :] * (1 + v[..., None])
    # warmer in the darker parts (kraft browns, it does not grey)
    img[..., 2] *= 1 - 0.06 * (-v).clip(0, 1)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    tmp = OUT.with_suffix(".tmp.png")
    Image.fromarray(img.clip(0, 255).astype(np.uint8)).save(tmp)
    tmp.replace(OUT)                                   # atomic: render workers may call make() at once
    return OUT


if __name__ == "__main__":
    print(make(force="--force" in sys.argv))
