"""The board of this film: a dark LED MARKET WALL, the face of an exchange display wall with every LED off. A black
louvred face, a fine square grid of unlit LEDs, and the seams of the wall's cabinets every 16 LEDs. Made once into
assets/prep/ledwall.png: a seamless 1024 px tile (2458 world px at the engine's board tile), so one LED sits every
76.8 world px. The tickers, blocks, grids and bricks of the film are LEDs of the same kind, lit.

    python3 films/097_market_cap/make_board.py [--force]
"""
import pathlib
import sys

import numpy as np
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE / "assets" / "prep" / "ledwall.png"
SKILL = HERE.parents[1] / ".claude" / "skills" / "cinematic-film" / "scripts"
BASE = np.array([8, 10, 12], np.float32)          # the black face (a hint of blue-green)
LED = np.array([25, 30, 33], np.float32)          # an unlit LED
PITCH = 32                                        # texture px per LED (1024 / 32 = 32 LEDs per tile)
CAB = 512                                         # cabinet seam every 16 LEDs


def make(size=1024, force=False):
    if OUT.exists() and not force:
        return OUT
    sys.path.insert(0, str(SKILL))
    from prep_assets import tile_noise
    mottle = 0.6 * tile_noise(size, 60, 91) + 0.4 * tile_noise(size, 14, 92)
    img = BASE[None, None, :] * (1 + 0.07 * mottle[..., None])
    # louvres: a faint horizontal ridge just above each LED row (the shade strips of an outdoor LED face)
    yy, xx = np.mgrid[0:size, 0:size].astype(np.float32)
    ly = (yy % PITCH) / PITCH
    img *= (1 + 0.10 * np.exp(-((ly - 0.18) / 0.05) ** 2))[..., None]
    # the LEDs: soft discs on the grid, each a little different
    rng = np.random.default_rng(93)
    n = size // PITCH
    var = 1 + 0.10 * rng.standard_normal((n, n))
    cx = (xx % PITCH) - PITCH / 2 + 0.5
    cy = (yy % PITCH) - PITCH / 2 + 0.5
    d = np.sqrt(cx ** 2 + cy ** 2)
    disc = np.clip((5.6 - d) / 1.6, 0, 1)                         # radius ~5 px, soft edge
    ring = np.clip((8.0 - d) / 1.5, 0, 1) - disc                    # the darker socket round it
    k = var[(yy // PITCH).astype(int) % n, (xx // PITCH).astype(int) % n]
    img = img * (1 - 0.35 * ring[..., None]) + (LED[None, None, :] * k[..., None] - img) * disc[..., None]
    # a tiny specular dot on each LED's upper left
    spec = np.clip((1.6 - np.sqrt((cx + 1.6) ** 2 + (cy + 1.6) ** 2)) / 1.2, 0, 1)
    img += 9 * spec[..., None]
    # cabinet seams (dark line + 1 px lighter edge), every 16 LEDs, in both directions
    for axis in (0, 1):
        coord = yy if axis == 0 else xx
        m = coord % CAB
        seam = ((m < 2) | (m > CAB - 1)).astype(np.float32)
        edge = ((m >= 2) & (m < 3)).astype(np.float32)
        img = img * (1 - 0.55 * seam[..., None]) + 5 * edge[..., None]
    OUT.parent.mkdir(parents=True, exist_ok=True)
    tmp = OUT.with_suffix(".tmp.png")
    Image.fromarray(img.clip(0, 255).astype(np.uint8)).save(tmp)
    tmp.replace(OUT)                                   # atomic: render workers may call make() at once
    return OUT


if __name__ == "__main__":
    print(make(force="--force" in sys.argv))
