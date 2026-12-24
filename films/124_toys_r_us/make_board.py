"""The textures of this film: THE STOCKROOM AFTER CLOSING. The back stockroom of a big toy store at night: a painted
concrete-block wall, blue-and-orange steel pallet racking, kraft toy cartons, charcoal debt crates, a manila tag.
scene.py draws the racking, the cartons, the crates, the signs and every word; this file makes the seamless textures
they are painted with (all tiled or sampled with drawImageRect, never an image shader).

Writes (once; --force redoes it) into assets/prep/:
  wall.png      painted concrete block (CMU) in running bond, cream paint over pores, roller lap marks, scuffs;
                1040 px = 2080 world px (4 blocks x 8 courses, block 520 x 260 incl. joints)
  floor.png     sealed concrete floor, trowel swirls, tyre marks, 1024 px = 4096 world px
  kraft.png     kraft corrugated board (fibre, flute shadows, mottling, scuffs), 1024 px = 2048 world px
  crate.png     charcoal-painted plywood (grain under paint, brush streaks, worn edges), 1024 px = 2048 world px
  manila.png    manila tag card (fibres, a little foxing), 512 px = 1024 world px

    python3 films/124_toys_r_us/make_board.py [--force] [name ...]
"""
import pathlib
import sys

import numpy as np
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

BLOCK_W, BLOCK_H = 520.0, 260.0       # one concrete block incl. its joint (world px)
WALL_W = 2080.0                       # world px of one wall tile (4 x 8 blocks)
FLOOR_W = 4096.0
KRAFT_W = 2048.0
CRATE_W = 2048.0
MANILA_W = 1024.0


def pnoise(h, w, sy, sx, seed):
    """Periodic (tileable) noise, unit std: sy / sx = cut-off in cycles across the tile (anisotropic)."""
    rng = np.random.default_rng(seed)
    n = rng.standard_normal((h, w))
    fy = np.fft.fftfreq(h)[:, None] * h / sy
    fx = np.fft.fftfreq(w)[None, :] * w / sx
    out = np.real(np.fft.ifft2(np.fft.fft2(n) * np.exp(-(fx ** 2 + fy ** 2))))
    return ((out - out.mean()) / (out.std() + 1e-9)).astype(np.float32)


def blur(a, r):
    h, w = a.shape[:2]
    fy, fx = np.fft.fftfreq(h)[:, None], np.fft.fftfreq(w)[None, :]
    g = np.exp(-2 * (np.pi * r) ** 2 * (fx ** 2 + fy ** 2))
    if a.ndim == 3:
        return np.stack([np.real(np.fft.ifft2(np.fft.fft2(a[..., i]) * g)) for i in range(a.shape[2])], -1).astype(np.float32)
    return np.real(np.fft.ifft2(np.fft.fft2(a) * g)).astype(np.float32)


def _save(img, name, mode="RGB"):
    PREP.mkdir(parents=True, exist_ok=True)
    out = PREP / name
    tmp = out.with_suffix(".tmp.png")
    Image.fromarray(img, mode).save(tmp)
    tmp.replace(out)                                   # atomic: render workers may call make() at once
    return out


# ------------------------------------------------------------------ the block wall
def make_wall(n=1040):
    """Painted CMU in running bond: each block its own tone, open pores the paint bridged, concave tooled joints
    (dark bed, a lit lower lip), roller lap marks, a few scuffs and drips."""
    rng = np.random.default_rng(124)
    k = n / WALL_W                                     # image px per world px (0.5)
    bw, bh = BLOCK_W * k, BLOCK_H * k                  # 260 x 130 px
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    course = np.floor(yy / bh)
    xo = xx + (course % 2) * bw / 2
    col = np.floor(xo / bw) % 4
    u = xo % bw                                        # px across the block
    v = yy % bh                                        # px down the course
    jw = 5.0                                           # joint width (px) = 10 world px
    du = np.minimum(u, bw - u)
    dv = np.minimum(v, bh - v)
    joint = np.clip(1.0 - (np.minimum(du, dv) - jw / 2) / 1.6, 0, 1)
    # per-block tone
    bid = (course.astype(int) % 8) * 4 + col.astype(int)
    tone = rng.uniform(0.95, 1.05, 32)[bid]
    paint = np.array([182, 172, 152], np.float32)      # cream paint (lit by warm lamps in the scene)
    img = paint * tone[..., None]
    # pores: small dark pits the paint did not fill, denser in some blocks
    pores = np.zeros((n, n), np.float32)
    npx = 9000
    px, py = rng.integers(0, n, npx), rng.integers(0, n, npx)
    pores[py, px] = rng.uniform(0.4, 1.0, npx)
    pores = blur(pores, 0.7) * 9
    img *= (1 - 0.35 * np.clip(pores, 0, 1))[..., None]
    img *= (1 + 0.045 * pnoise(n, n, 120, 120, 2))[..., None]                 # block grain under the paint
    img *= (1 + 0.035 * pnoise(n, n, 10, 10, 3))[..., None]
    # roller lap marks: soft vertical bands
    img *= (1 + 0.03 * pnoise(n, n, 1.5, 22, 4))[..., None]
    # joints: concave, a dark bed with a lit lower lip
    lip = np.clip(1 - np.abs(v - (jw / 2 + 2.0)) / 1.5, 0, 1) * (du > jw / 2)
    img = img * (1 - 0.42 * joint[..., None]) + np.array([30, 26, 20], np.float32) * 0 * joint[..., None]
    img *= (1 + 0.10 * lip)[..., None]
    shade = np.clip(1 - np.abs(v - (bh - jw / 2 - 2.0)) / 2.0, 0, 1) * (du > jw / 2)
    img *= (1 - 0.12 * shade)[..., None]
    # scuffs and a few drips
    sc = np.clip(pnoise(n, n, 40, 8, 5) - 1.6, 0, None)
    img *= (1 - 0.25 * np.clip(sc, 0, 1))[..., None]
    for _ in range(10):
        x0 = rng.uniform(0, n)
        y0 = rng.uniform(0, n)
        ln = rng.uniform(20, 90)
        d = np.abs(((xx - x0 + n / 2) % n) - n / 2)
        dy = ((yy - y0) % n)
        drip = np.clip(1 - d / 1.6, 0, 1) * (dy < ln) * (1 - dy / ln)
        img *= (1 - 0.10 * drip)[..., None]
    return _save(img.clip(0, 255).astype(np.uint8), "wall.png")


def make_floor(n=1024):
    """Sealed grey concrete: broad mottling, trowel swirls, fine aggregate, a dark tyre arc or two."""
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    g = 100 + 14 * pnoise(n, n, 4, 4, 61) + 6 * pnoise(n, n, 30, 30, 62)
    ang = np.arctan2(yy - n / 2, xx - n / 2)
    g += 5 * np.sin(ang * 9 + pnoise(n, n, 3, 3, 63) * 2.5) * np.clip(pnoise(n, n, 5, 5, 64), 0, None)
    agg = np.clip(pnoise(n, n, 300, 300, 65) - 1.4, 0, None)
    g -= 18 * agg
    img = np.stack([g * 0.98, g * 0.97, g * 0.94], -1)
    tyre = np.clip(1 - np.abs(np.hypot(xx - 300, yy + 900) - 1500) / 18, 0, 1) * 0.25
    img *= (1 - tyre)[..., None]
    return _save(img.clip(0, 255).astype(np.uint8), "floor.png")


def make_kraft(n=1024):
    """Kraft corrugated board: long fibres, the faint ribs of the flutes under the liner, mottled tone, scuffs."""
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    base = np.array([178, 138, 92], np.float32)
    t = (1 + 0.06 * pnoise(n, n, 5, 5, 71) + 0.03 * pnoise(n, n, 30, 30, 72))
    fib = pnoise(n, n, 600, 40, 73) * 0.05 + pnoise(n, n, 300, 18, 74) * 0.04       # fibres run along x
    flute = 0.025 * np.sin(yy / n * 2 * np.pi * 96)                                  # flute ribs (horizontal)
    img = base * (t + fib + flute)[..., None]
    sc = np.clip(pnoise(n, n, 20, 60, 75) - 1.7, 0, None)
    img *= (1 - 0.3 * np.clip(sc, 0, 1))[..., None]
    img += np.array([10, 8, 4], np.float32) * np.clip(pnoise(n, n, 8, 8, 76), 0, None)[..., None]
    return _save(img.clip(0, 255).astype(np.uint8), "kraft.png")


def make_crate(n=1024):
    """Charcoal-painted plywood: plies' grain showing through brushed paint, worn lighter at random edges."""
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    warp = pnoise(n, n, 3, 2, 81) * 30
    grain = np.sin((xx + warp) / n * 2 * np.pi * 26 + pnoise(n, n, 2, 1.5, 82) * 1.5)
    base = np.array([54, 56, 60], np.float32)
    g = 1 + 0.06 * grain + 0.05 * pnoise(n, n, 6, 6, 83)
    brush = 0.04 * pnoise(n, n, 120, 3, 84)
    img = base * (g + brush)[..., None]
    wear = np.clip(pnoise(n, n, 10, 10, 85) - 1.5, 0, None)
    img += np.array([40, 36, 30], np.float32) * np.clip(wear, 0, 1)[..., None]
    return _save(img.clip(0, 255).astype(np.uint8), "crate.png")


def make_manila(n=512):
    """Manila tag card: warm buff with fibres and a little foxing."""
    base = np.array([226, 196, 132], np.float32)
    g = 1 + 0.04 * pnoise(n, n, 6, 6, 91) + 0.03 * pnoise(n, n, 200, 60, 92)
    img = base * g[..., None]
    fox = np.clip(pnoise(n, n, 14, 14, 93) - 1.8, 0, None)
    img *= (1 - 0.18 * np.clip(fox, 0, 1))[..., None]
    return _save(img.clip(0, 255).astype(np.uint8), "manila.png")


def make(force=False):
    jobs = {"wall.png": make_wall, "floor.png": make_floor, "kraft.png": make_kraft, "crate.png": make_crate,
            "manila.png": make_manila}
    out = []
    for name, fn in jobs.items():
        p = PREP / name
        out.append(p if (p.exists() and not force) else fn())
    return out


if __name__ == "__main__":
    only = [a for a in sys.argv[1:] if not a.startswith("--")]
    if only:
        for name in only:
            print(globals()["make_" + name]())
    else:
        for p in make(force="--force" in sys.argv):
            print(p)
