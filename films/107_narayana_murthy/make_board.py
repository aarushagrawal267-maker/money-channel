"""The board of this film: THE GLASS-TOPPED DESK. A 1980s Indian office desk seen from straight above under a warm
desk lamp: a thick sheet of plate glass laid over oxblood felt. This file makes only the felt (what shows through the
glass everywhere); the glass itself (its sheen, hairline scratches and dust, the lettering etched and gilded on it, the
shadows things on it throw down onto the felt) and everything lying on the glass are drawn by scene.py.

Writes (once; --force redoes it) a seamless 1024 px tile (2458 world px at the engine's tile):
  assets/prep/felt.png   pressed wool felt, oxblood, with its short fibres and the soft mottle of a well-used desk

    python3 films/107_narayana_murthy/make_board.py [--force]
"""
import pathlib
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"
SKILL = HERE.parents[1] / ".claude" / "skills" / "cinematic-film" / "scripts"
FELT = np.array([74, 19, 25], np.float32)          # oxblood felt under the glass


def _noise(size, scale, seed):
    sys.path.insert(0, str(SKILL))
    from prep_assets import tile_noise
    return tile_noise(size, scale, seed)


def _save(img, name):
    PREP.mkdir(parents=True, exist_ok=True)
    out = PREP / name
    tmp = out.with_suffix(".tmp.png")
    Image.fromarray(img).save(tmp)
    tmp.replace(out)                                 # atomic: render workers may call make() at once
    return out


def _fibres(size, n, rng, length=(4, 16), seed_shift=0):
    """n short curved fibres drawn with wrap-around (the tile stays seamless); returns a -1..1 map."""
    big = Image.new("L", (size * 3, size * 3), 128)
    d = ImageDraw.Draw(big)
    for _ in range(n):
        x, y = rng.uniform(0, size, 2)
        ang = rng.uniform(0, np.pi)
        L = rng.uniform(*length)
        bend = rng.uniform(-0.6, 0.6)
        v = int(128 + rng.choice([-1, 1]) * rng.uniform(25, 70))
        pts = []
        for k in range(5):
            u = k / 4 - 0.5
            a = ang + bend * u
            pts.append((x + u * L * np.cos(a), y + u * L * np.sin(a)))
        for ox in (0, size, 2 * size):
            for oy in (0, size, 2 * size):
                d.line([(px + ox, py + oy) for px, py in pts], fill=v, width=1)
    arr = np.asarray(big.filter(ImageFilter.GaussianBlur(0.45)), np.float32)[size:2 * size, size:2 * size]
    return (arr - 128) / 70


def make_felt(size=1024):
    rng = np.random.default_rng(107)
    fine = _fibres(size, 26000, rng)
    long_ = _fibres(size, 2600, rng, length=(14, 34))
    grain = rng.standard_normal((size, size)).astype(np.float32)
    mottle = 0.6 * _noise(size, 6, 3) + 0.4 * _noise(size, 15, 4)       # pressed, worn patches
    wear = _noise(size, 3, 5)                                             # elbows and papers: a little paler
    v = 0.10 * fine + 0.05 * long_ + 0.035 * grain + 0.06 * mottle + 0.035 * wear
    img = FELT[None, None, :] * (1 + v[..., None])
    img[..., 0] *= 1 + 0.025 * mottle                                     # a touch redder where it is thicker
    img[..., 2] *= 1 - 0.02 * mottle
    return _save(img.clip(0, 255).astype(np.uint8), "felt.png")


def make(force=False):
    p = PREP / "felt.png"
    return [p if (p.exists() and not force) else make_felt()]


if __name__ == "__main__":
    for p in make(force="--force" in sys.argv):
        print(p)
