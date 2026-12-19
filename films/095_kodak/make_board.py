"""The board of this film: a DARKROOM wall (matte black paint, warm, faintly lit by a red safelight), made once into
assets/prep/darkroom.png. A seamless 1024 px tile (2458 world px): near-black with a little paper-like noise and soft
vertical roller streaks (integer periods, so the tiles join without a seam). The red safelight itself is drawn by the
scene (Glow items), not baked into the tile, so it never repeats.

Also makes assets/prep/pixels100.png: photo P01 (already graded black and white by prep_assets.py) shrunk to exactly
100 x 100 pixels, for the 'what 100 x 100 pixels looks like' illustration (labelled ILLUSTRATION on screen).

    python3 films/095_kodak/make_board.py [--force]
"""
import math
import pathlib
import sys

import numpy as np
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE / "assets" / "prep" / "darkroom.png"
PIX = HERE / "assets" / "prep" / "pixels100.png"
SKILL = HERE.parents[1] / ".claude" / "skills" / "cinematic-film" / "scripts"
BASE = (25, 14, 13)                     # matte black paint under a red safelight


def make(size=1024, force=False):
    if not OUT.exists() or force:
        sys.path.insert(0, str(SKILL))
        from prep_assets import tile_noise
        n = 0.55 * tile_noise(size, 80, 61) + 0.45 * tile_noise(size, 9, 62)
        x = np.arange(size, dtype=np.float32)[None, :]
        streak = (0.5 * np.sin(2 * math.pi * 7 * x / size + 0.4) + 0.3 * np.sin(2 * math.pi * 19 * x / size + 1.9)
                  + 0.2 * np.sin(2 * math.pi * 41 * x / size + 0.7))
        k = 1 + 0.06 * n + 0.025 * streak
        a = np.array(BASE, np.float32)[None, None, :] * k[..., None]
        OUT.parent.mkdir(parents=True, exist_ok=True)
        tmp = OUT.with_suffix(".tmp.png")
        Image.fromarray(a.clip(0, 255).astype(np.uint8)).save(tmp)
        tmp.replace(OUT)                                   # atomic: render workers may call make() at once
    if not PIX.exists() or force:
        src = HERE / "assets" / "prep" / "photos" / "P01.jpg"
        im = Image.open(src).convert("L")
        w, h = im.size
        s = min(w, h)                                      # square crop around the tower (upper middle)
        box = ((w - s) // 2, 0, (w - s) // 2 + s, s)
        im = im.crop(box).resize((100, 100), Image.LANCZOS)
        tmp = PIX.with_suffix(".tmp.png")
        im.save(tmp)
        tmp.replace(PIX)
    return OUT


if __name__ == "__main__":
    print(make(force="--force" in sys.argv))
