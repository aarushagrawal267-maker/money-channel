"""The board of this film: THE PLUMBING ROOM. A dark poured-concrete wall in a utility basement, cast in plywood
formwork: large smooth panels with fine seams, six tie holes per panel, air pockets, a cloudy mottle and faint water
streaks. Everything on it belongs to the hidden plumbing of a trade: copper pipes on brackets, glass pneumatic tubes
with capsules, valves, a gauge, enamel plates and sprayed stencils.

Made once into assets/prep/concrete.png: a seamless 1024 px tile (2458 world px at the engine's board tile), so one
formwork panel (512 x 256 px) is 1229 x 614 world px.

    python3 films/100_buying_a_share/make_board.py [--force]
"""
import pathlib
import sys

import numpy as np
from PIL import Image, ImageFilter

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE / "assets" / "prep" / "concrete.png"
SKILL = HERE.parents[1] / ".claude" / "skills" / "cinematic-film" / "scripts"
BASE = np.array([66, 67, 66], np.float32)          # cast concrete in a dim basement (neutral, a hint cool)
PW, PH = 512, 256                                   # one formwork panel (texture px)


def _blur(a, r):
    lo, hi = float(a.min()), float(a.max())
    u8 = ((a - lo) / max(1e-6, hi - lo) * 255).astype(np.uint8)
    b = np.asarray(Image.fromarray(u8).filter(ImageFilter.GaussianBlur(r)), np.float32) / 255
    return b * (hi - lo) + lo


def _wrap_blur(a, r):
    """Gaussian blur that wraps around the edges (keeps the tile seamless)."""
    n = a.shape[0]
    big = np.tile(a, (3, 3))
    return _blur(big, r)[n:2 * n, n:2 * n]


def make(size=1024, force=False):
    if OUT.exists() and not force:
        return OUT
    sys.path.insert(0, str(SKILL))
    from prep_assets import tile_noise
    rng = np.random.default_rng(100)
    yy, xx = np.mgrid[0:size, 0:size].astype(np.float32)
    # cloudy mottle of the pour + fine sandy grain
    v = 0.055 * tile_noise(size, 3, 101) + 0.035 * tile_noise(size, 9, 102) + 0.018 * tile_noise(size, 40, 103)
    v += 0.012 * tile_noise(size, 300, 104)
    # each panel a slightly different tone (the plywood sheets soaked up the water differently)
    pi = (xx // PW).astype(int) + 7 * (yy // PH).astype(int)
    tone = rng.normal(0, 0.028, 64)
    v += tone[pi % 64]
    # inside each panel, a faint grain of the plywood face (horizontal streaks)
    v += 0.012 * tile_noise(size, 6, 105) * (0.5 + 0.5 * np.sin(2 * np.pi * yy / 37 + 3 * tile_noise(size, 4, 106)))
    # panel seams: a thin dark line with a light lip under it (the step between two sheets)
    mx, my = xx % PW, yy % PH
    seam = np.exp(-((np.minimum(mx, PW - mx)) / 1.3) ** 2) + np.exp(-((np.minimum(my, PH - my)) / 1.3) ** 2)
    lip = np.exp(-(((my - 2.6) % PH) / 1.2) ** 2) + np.exp(-(((mx - 2.6) % PW) / 1.2) ** 2)
    v += -0.20 * np.clip(seam, 0, 1) + 0.05 * np.clip(lip, 0, 1)
    # tie holes: 3 x 2 per panel, a dark cone with a soft lighter ring and a faint drip below
    holes = np.zeros((size, size), np.float32)
    for hx in (PW / 6, PW / 2, 5 * PW / 6):
        for hy in (PH / 4, 3 * PH / 4):
            cx = (mx - hx); cy = (my - hy)
            d = np.sqrt(cx ** 2 + cy ** 2)
            holes += -0.55 * np.clip((7.5 - d) / 2.2, 0, 1)               # the recess
            holes += 0.07 * np.exp(-((d - 10.5) / 2.0) ** 2)            # its ring
            drip = np.exp(-(cx / 3.0) ** 2) * np.clip(cy / 40, 0, 1) * np.exp(-cy / 60) * (cy > 0)
            holes += -0.05 * drip
    v += holes
    # air pockets (bugholes): small dark pits, a few larger
    pits = np.zeros((size, size), np.float32)
    for _ in range(1700):
        x0, y0 = rng.uniform(0, size, 2)
        r = rng.choice([0.8, 1.1, 1.6, 2.4], p=[0.45, 0.3, 0.18, 0.07])
        i0, j0 = int(y0), int(x0)
        for di in range(-3, 4):
            for dj in range(-3, 4):
                d = np.hypot(di, dj)
                if d <= r + 0.5:
                    pits[(i0 + di) % size, (j0 + dj) % size] -= rng.uniform(0.5, 1.0) * max(0, 1 - d / (r + 0.6))
    v += 0.32 * _wrap_blur(pits, 0.6)
    # faint water streaks running down from the seams (darker, long, narrow)
    streak = np.zeros((size, size), np.float32)
    for _ in range(22):
        x0 = rng.uniform(0, size)
        y0 = rng.integers(0, size // PH) * PH
        L = rng.uniform(60, 220)
        w = rng.uniform(2, 7)
        dx = ((xx - x0 + size / 2) % size) - size / 2
        dy = (yy - y0) % size
        streak += np.exp(-(dx / w) ** 2) * np.clip(1 - dy / L, 0, 1) * (dy < L) * rng.uniform(0.4, 1.0)
    v += -0.05 * _wrap_blur(streak, 2.0)
    img = BASE[None, None, :] * (1 + v[..., None])
    # darker areas a touch warmer (damp), lighter a touch cooler (dry cement)
    img[..., 0] *= 1 + 0.04 * (-v).clip(0, 1)
    img[..., 2] *= 1 + 0.03 * v.clip(0, 1)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    tmp = OUT.with_suffix(".tmp.png")
    Image.fromarray(img.clip(0, 255).astype(np.uint8)).save(tmp)
    tmp.replace(OUT)                                   # atomic: render workers may call make() at once
    return OUT


if __name__ == "__main__":
    print(make(force="--force" in sys.argv))
