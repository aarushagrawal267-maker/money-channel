"""The board of this film: THE WEIGH-HOUSE WALL. A wall of hand-made indigo glazed tiles, the kind an old weigh-house
or a merchant's back room is lined with: square tiles, each fired a little differently (ink, indigo, cobalt and a
few nearly black), the glaze pooled darker at the edges and thinner on the raised rims, a soft sheen of the room's
light across each tile, fine crackle in the glaze, iron specks and pinholes, and dark grey grout between them,
slightly wavy because the tiles are hand-cut. It is dark enough that the burned captions read on it anywhere.
Everything on it (the brass balance and its bracket, the weights, the enamel signs, the manila tags, the clipboard,
the weigh ticket, the lamp) is drawn by scene.py.

Writes (once; --force redoes it) a seamless 2304 px image: assets/prep/tiles.png, 12 x 12 tiles. scene.py draws it at
TILE_WORLD = 7680 world px, so one tile is TILE = 640 world px (grout lines on multiples of 640).

    python3 films/110_no_cost_emi/make_board.py [--force]
"""
import pathlib
import sys

import numpy as np
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"
SKILL = HERE.parents[1] / ".claude" / "skills" / "cinematic-film" / "scripts"
SIZE = 2304                           # image px
N = 12                                # tiles across the image
TILE_WORLD = 7680                     # world px per image (scene.py)
TILE = TILE_WORLD // N                # 640 world px per ceramic tile
GROUT = np.array([30, 32, 38], np.float32)
PALETTE = np.array([                  # glaze colours: weight, rgb
    [0.34, 23, 28, 62],               # indigo
    [0.22, 26, 34, 74],               # cobalt
    [0.20, 18, 21, 46],               # ink
    [0.13, 29, 32, 57],               # slate indigo
    [0.08, 14, 16, 30],               # blue-black
    [0.03, 31, 41, 86],               # a brighter cobalt now and then
], np.float32)


def _noise(size, scale, seed):
    sys.path.insert(0, str(SKILL))
    from prep_assets import tile_noise
    return tile_noise(size, scale, seed).astype(np.float32)


def _save(img, name):
    PREP.mkdir(parents=True, exist_ok=True)
    out = PREP / name
    tmp = out.with_suffix(".tmp.png")
    Image.fromarray(img).save(tmp)
    tmp.replace(out)                                 # atomic: render workers may call make() at once
    return out


def _crackle(size, n, seed):
    """Periodic Voronoi edge map (0..1): fine glaze crackle."""
    rng = np.random.default_rng(seed)
    pts = rng.uniform(0, size, (n, 2)).astype(np.float32)
    pts = np.concatenate([pts + np.array([dx, dy], np.float32) * size for dx in (-1, 0, 1) for dy in (-1, 0, 1)])
    out = np.zeros((size, size), np.float32)
    step = 128
    ys, xs = np.mgrid[0:step, 0:step].astype(np.float32)
    for by in range(0, size, step):
        for bx in range(0, size, step):
            near = pts[(np.abs(pts[:, 0] - bx - step / 2) < step * 1.6) & (np.abs(pts[:, 1] - by - step / 2) < step * 1.6)]
            d = np.sqrt((xs[..., None] + bx - near[:, 0]) ** 2 + (ys[..., None] + by - near[:, 1]) ** 2)
            d.sort(axis=-1)
            out[by:by + step, bx:bx + step] = np.clip(1.0 - (d[..., 1] - d[..., 0]) / 1.6, 0, 1)
    return out


def make_tiles(size=SIZE):
    rng = np.random.default_rng(110)
    T = size / N
    yy, xx = np.mgrid[0:size, 0:size].astype(np.float32)
    # hand-cut tiles: the joints wander a little (periodic, so the image still tiles)
    X = xx + 1.6 * _noise(size, 9, 11)
    Y = yy + 1.6 * _noise(size, 9, 12)
    ti = np.floor(X / T).astype(int) % N
    tj = np.floor(Y / T).astype(int) % N
    u = (X / T) % 1.0
    v = (Y / T) % 1.0
    de = np.minimum(np.minimum(u, 1 - u), np.minimum(v, 1 - v)) * T          # px to the nearest joint
    # per-tile glaze
    w = PALETTE[:, 0] / PALETTE[:, 0].sum()
    pick = rng.choice(len(PALETTE), size=(N, N), p=w)
    base = PALETTE[pick, 1:] * rng.uniform(0.92, 1.06, (N, N, 1)).astype(np.float32)
    sheen_c = rng.uniform(0.15, 0.85, (N, N)).astype(np.float32)          # where the room's light crosses the tile
    sheen_a = rng.uniform(0.05, 0.13, (N, N)).astype(np.float32)
    sheen_ang = rng.uniform(0.55, 1.0, (N, N)).astype(np.float32)          # mostly diagonal
    crack_on = (rng.random((N, N)) < 0.45).astype(np.float32)
    img = base[tj, ti].copy()
    # glaze pools darker toward the joints, thinner (lighter) on the domed middle
    edge = np.exp(-de / (0.075 * T))
    dome = 1.0 + 0.07 * (1 - ((u - 0.5) ** 2 + (v - 0.5) ** 2) * 4)
    light = 1.0 + 0.10 * (0.5 - (u + v) / 2)                                # the lamp is up and to the left
    und = 1.0 + 0.05 * _noise(size, 30, 13) + 0.035 * _noise(size, 90, 14)  # wavy glaze
    k = dome * light * und * (1 - 0.32 * edge)
    img *= k[..., None]
    # raised rims: a thin bright line on the top and left edges, a dark one on the bottom and right
    rim_tl = np.exp(-np.maximum(0, np.minimum(u, v) * T - 3.0) / 1.6) * (de > 3.2)
    rim_br = np.exp(-np.minimum(1 - u, 1 - v) * T / 2.6) * (de > 0.6)
    img += (np.array([70, 86, 140], np.float32) * 0.42 * rim_tl[..., None])
    img *= (1 - 0.35 * rim_br)[..., None]
    # sheen: a soft band of reflected light across each tile, cool white
    ang = sheen_ang[tj, ti]
    s = (u * ang + v * (1 - ang)) - sheen_c[tj, ti]
    band = 0.75 * np.exp(-(s / 0.05) ** 2) + 0.45 * np.exp(-(s / 0.16) ** 2)
    band *= (1 - edge) * (0.85 + 0.15 * _noise(size, 60, 15))
    img += np.array([120, 140, 190], np.float32) * (sheen_a[tj, ti] * np.clip(band, 0, 1.2))[..., None]
    # crackle in the glaze (some tiles), pinholes and iron specks
    cr = _crackle(size, 7000, 16) * crack_on[tj, ti]
    img *= (1 - 0.13 * cr)[..., None]
    sp = rng.random((size, size))
    img[sp > 0.99965] *= 0.45
    img[(sp < 0.00025)] = img[(sp < 0.00025)] * 0.6 + np.array([120, 130, 160], np.float32) * 0.4
    # grout: dark, a little sandy, recessed (a soft shadow next to it on the tiles)
    g = np.clip((3.2 + 0.7 - de) / 1.4, 0, 1)
    gro = GROUT[None, None, :] * (1 + 0.12 * _noise(size, 200, 17))[..., None]
    shadow = np.clip((7.0 - de) / 4.0, 0, 1) * (1 - g)
    img *= (1 - 0.35 * shadow)[..., None]
    img = img * (1 - g[..., None]) + gro * g[..., None]
    return _save(np.clip(img, 0, 255).astype(np.uint8), "tiles.png")


def make(force=False):
    p = PREP / "tiles.png"
    return [p if (p.exists() and not force) else make_tiles()]


if __name__ == "__main__":
    for p in make(force="--force" in sys.argv):
        print(p)
