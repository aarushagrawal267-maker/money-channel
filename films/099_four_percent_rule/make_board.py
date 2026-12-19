"""The board of this film: THE WALNUT DESK. The top of an old dark walnut desk under a warm lamp: long straight
grain with a slow wavy figure, fine dark grain lines, open pores, and a soft satin sheen. Everything on it belongs to
a retirement planner's desk: brass coins of $10,000 in a walnut counting tray, cream index cards, brass rulers
engraved in years, a red rubber stamp, photos laid on the wood.

Made once into assets/prep/walnut.png: a seamless 1024 px tile (2458 world px at the engine's board tile).

    python3 films/099_four_percent_rule/make_board.py [--force]
"""
import pathlib
import sys

import numpy as np
from PIL import Image, ImageFilter

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE / "assets" / "prep" / "walnut.png"
SKILL = HERE.parents[1] / ".claude" / "skills" / "cinematic-film" / "scripts"
BASE = np.array([70, 45, 30], np.float32)          # walnut heartwood, oiled


def make(size=1024, force=False):
    if OUT.exists() and not force:
        return OUT
    sys.path.insert(0, str(SKILL))
    from prep_assets import tile_noise
    rng = np.random.default_rng(99)
    yy, xx = np.mgrid[0:size, 0:size].astype(np.float32)
    S = float(size)
    # warps (tileable): the grain wanders slowly up and down along the board
    w1 = 26 * tile_noise(size, 2.2, 991) + 9 * tile_noise(size, 6, 992)
    w2 = 10 * tile_noise(size, 4, 993) + 3 * tile_noise(size, 14, 994)
    w3 = 4 * tile_noise(size, 9, 995)
    tau = 2 * np.pi
    # broad figure bands (light / dark heartwood), mid stripes, thin dark grain lines
    figure = 0.55 * np.sin(tau * 5 * (yy + w1) / S) + 0.45 * np.sin(tau * 11 * (yy + 0.7 * w1 + w2) / S + 1.3)
    mid = np.sin(tau * 29 * (yy + w1 + w2) / S)
    thin = np.abs(np.sin(tau * 71 * (yy + w1 + w2 + w3) / S))
    lines = (1 - thin) ** 6                                    # sharp dark lines where sin crosses 0
    thin2 = np.abs(np.sin(tau * 137 * (yy + w1 + w2 + 1.6 * w3) / S + 0.7))
    lines2 = (1 - thin2) ** 10
    # the lines fade in and out along their length, as real grain does
    along = 0.5 + 0.5 * tile_noise(size, 7, 996).clip(-2, 2) / 2
    v = 0.085 * figure + 0.035 * mid - 0.16 * lines * along - 0.07 * lines2 * (1 - along)
    # low mottle (oil, light) + fine fibre noise
    v += 0.04 * tile_noise(size, 3, 997) + 0.018 * tile_noise(size, 120, 998)
    # pores: short dark dashes along the grain
    pores = np.zeros((size, size), np.float32)
    for _ in range(4200):
        x0, y0 = rng.uniform(0, size, 2)
        L = rng.uniform(3, 13)
        s = rng.uniform(0.4, 1.0)
        for k in range(int(L) + 1):
            pores[int(y0) % size, int(x0 + k) % size] -= s
    pores = np.asarray(Image.fromarray(((pores.clip(-1, 1) + 1) * 127.5).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.5)),
                       np.float32) / 127.5 - 1
    v += 0.22 * pores
    img = BASE[None, None, :] * (1 + v[..., None])
    # darker grain goes redder (walnut), lighter figure goes a touch golden
    img[..., 0] *= 1 + 0.05 * (-v).clip(0, 1)
    img[..., 2] *= 1 - 0.10 * (-v).clip(0, 1)
    img[..., 1] *= 1 + 0.03 * v.clip(0, 1)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    tmp = OUT.with_suffix(".tmp.png")
    Image.fromarray(img.clip(0, 255).astype(np.uint8)).save(tmp)
    tmp.replace(OUT)                                   # atomic: render workers may call make() at once
    return OUT


if __name__ == "__main__":
    print(make(force="--force" in sys.argv))
