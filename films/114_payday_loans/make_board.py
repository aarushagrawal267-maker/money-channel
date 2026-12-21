"""The board of this film: THE TIME-CLOCK WALL. The steel wall of a factory's clocking-in station, seen straight on
under a cold fluorescent tube: sheet steel painted in blue-grey HAMMERTONE enamel (the hammered, dimpled metallic
finish of old machinery and time clocks), cell after cell of shallow dimples with bright metallic rims and a few
flakes, a slow mottle where the paint went on thicker, and one panel seam with pan-head screws every 4096 world px
(it runs down the gap between the two columns). Everything else (the time cards, racks, the clock, the Dymo tape and
the stencilled paint) is drawn by scene.py.

Writes (once; --force redoes it) into assets/prep/:
  steel.png    a seamless 2048 px tile of the hammertone wall (scene.py draws it 4096 world px wide: 2 world px
               per image px, one dimple about 110 world px across)
  manila.png   buff time-card stock, a seamless 1024 px tile (fibres, flecks, a soft mottle)
  mint.png     pale green card stock (the credit union's card), same make

    python3 films/114_payday_loans/make_board.py [--force]
"""
import pathlib
import sys

import numpy as np
from PIL import Image, ImageFilter

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"
SKILL = HERE.parents[1] / ".claude" / "skills" / "cinematic-film" / "scripts"
N = 2048                     # steel tile, image px (drawn 4096 world px)


def _noise(size, scale, seed):
    sys.path.insert(0, str(SKILL))
    from prep_assets import tile_noise
    return tile_noise(size, scale, seed)


def _save(img, name, mode="RGB"):
    PREP.mkdir(parents=True, exist_ok=True)
    out = PREP / name
    tmp = out.with_suffix(".tmp.png")
    Image.fromarray(img, mode).save(tmp)
    tmp.replace(out)                                   # atomic: render workers may call make() at once
    return out


def _blur(a, r):
    """Gaussian blur of a square array, periodic (FFT), so a tile stays seamless."""
    n = a.shape[0]
    f = np.fft.fftfreq(n)
    g = np.exp(-2 * (np.pi * r) ** 2 * (f[:, None] ** 2 + f[None, :] ** 2))
    return np.real(np.fft.ifft2(np.fft.fft2(a) * g)).astype(np.float32)


def make_steel():
    n = N
    rng = np.random.default_rng(5)
    # hammertone: shallow round dimples, as if the steel had been hammered all over. Worley (cellular) noise on a
    # jittered grid that wraps: each cell is a dish around its point, ridges where two dishes meet.
    G = 38                                             # cells across the tile (one dimple ~54 px = ~108 world px)
    sp = n / G
    pts = np.stack([(np.arange(G)[None, :] + rng.uniform(0.12, 0.88, (G, G))) * sp,
                    (np.arange(G)[:, None] + rng.uniform(0.12, 0.88, (G, G))) * sp], -1)
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    ci, cj = (yy // sp).astype(int), (xx // sp).astype(int)
    f1 = np.full((n, n), 1e9, np.float32)
    f2 = np.full((n, n), 1e9, np.float32)
    for di in (-1, 0, 1):
        for dj in (-1, 0, 1):
            ii, jj = (ci + di) % G, (cj + dj) % G
            px = pts[ii, jj, 0] + np.where(cj + dj >= G, n, 0) - np.where(cj + dj < 0, n, 0)
            py = pts[ii, jj, 1] + np.where(ci + di >= G, n, 0) - np.where(ci + di < 0, n, 0)
            d = np.sqrt((xx - px) ** 2 + (yy - py) ** 2)
            f2 = np.where(d < f1, f1, np.minimum(f2, d))
            f1 = np.minimum(f1, d)
    h = (f1 / sp) ** 2 * 0.8 + 0.012 * _noise(n, 60, 14) + 0.004 * _noise(n, 160, 15)
    h = _blur(h, 2.2)
    gy, gx = np.gradient(h)
    k = 22.0
    nx, ny, nz = -gx * k, -gy * k, np.ones_like(h)
    norm = np.sqrt(nx * nx + ny * ny + nz * nz)
    nx, ny, nz = nx / norm, ny / norm, nz / norm
    L = np.array([-0.45, -0.55, 0.70]); L = L / np.linalg.norm(L)        # tube light above, a little left
    diff = np.clip(nx * L[0] + ny * L[1] + nz * L[2], 0, 1)
    H = L + np.array([0, 0, 1.0]); H = H / np.linalg.norm(H)
    spec = np.clip(nx * H[0] + ny * H[1] + nz * H[2], 0, 1) ** 28
    mott = 0.05 * _noise(n, 3, 21) + 0.03 * _noise(n, 9, 22)
    base = np.array([46, 55, 62], np.float32)
    lum = 0.80 + 0.30 * (diff - diff.mean()) / (diff.std() + 1e-6) * 0.20 + mott
    img = base[None, None, :] * lum[..., None]
    img += np.array([120, 132, 140], np.float32)[None, None, :] * (spec * 0.18)[..., None]
    # metallic flakes (aluminium pigment): sparse tiny glints
    fl = (rng.random((n, n)) > 0.9978).astype(np.float32) * rng.uniform(0.3, 1.0, (n, n)).astype(np.float32)
    fl = _blur(fl, 0.7)
    img += np.array([150, 160, 168], np.float32)[None, None, :] * (fl * 1.1)[..., None]
    # the panel seam at x = 0 (wraps at the tile edge): a dark groove, a lit lip, pan-head screws every 512 px
    xx = np.arange(n, dtype=np.float32)
    dx = np.minimum(xx, n - xx)                        # distance to the seam, image px
    groove = np.exp(-(dx / 3.0) ** 2)
    lip = np.exp(-((xx - 6.0) / 2.5) ** 2) * 0.55
    img *= (1 - 0.75 * groove)[None, :, None]
    img += np.array([70, 78, 84], np.float32)[None, None, :] * lip[None, :, None]
    yy, xxg = np.mgrid[0:n, 0:n].astype(np.float32)
    for sy in range(256, n, 512):
        for sx in (34.0, n - 34.0):
            d = np.sqrt((xxg - sx) ** 2 + (yy - sy) ** 2)
            m = d < 15
            if not m.any():
                continue
            r = np.clip(d / 13.0, 0, 1)
            dome = np.sqrt(np.clip(1 - r * r, 0, 1))
            sh = np.clip(((xxg - sx) * -0.6 + (yy - sy) * -0.8) / 13.0, -1, 1)
            col = np.array([96, 102, 106], np.float32)[None, None, :] * (0.55 + 0.45 * dome[..., None]) + \
                np.array([110, 112, 112], np.float32)[None, None, :] * (np.clip(sh, 0, 1) ** 2 * dome)[..., None]
            slot = (np.abs((xxg - sx) * 0.7 - (yy - sy) * 0.7) < 1.6) & (d < 9.5)
            col[slot] *= 0.35
            a = np.clip(14.5 - d, 0, 1)[..., None]
            ring = np.exp(-((d - 15.5) / 1.6) ** 2)[..., None]
            img = img * (1 - a) + col * a
            img *= (1 - 0.45 * ring)
    return _save(img.clip(0, 255).astype(np.uint8), "steel.png")


def make_card(name, rgb, seed, n=1024):
    """Card stock: soft mottle, short fibres, a few darker flecks; seamless."""
    rng = np.random.default_rng(seed)
    base = np.array(rgb, np.float32)
    m = 0.035 * _noise(n, 5, seed) + 0.025 * _noise(n, 18, seed + 1) + 0.02 * _noise(n, 120, seed + 2)
    fib = np.zeros((n, n), np.float32)
    for _ in range(2600):
        x, y = rng.uniform(0, n, 2)
        ang = rng.uniform(0, np.pi)
        ln = rng.uniform(6, 22)
        for s in np.linspace(-ln / 2, ln / 2, int(ln)):
            fib[int(y + s * np.sin(ang)) % n, int(x + s * np.cos(ang)) % n] += rng.uniform(-1, 1)
    fib = _blur(fib, 0.6)
    fl = (rng.random((n, n)) > 0.9993).astype(np.float32)
    fl = _blur(fl, 0.9) * 6
    v = 1 + m + 0.05 * fib - 0.35 * np.clip(fl, 0, 1)
    img = base[None, None, :] * v[..., None]
    return _save(img.clip(0, 255).astype(np.uint8), f"{name}.png")


def make(force=False):
    jobs = {
        "steel.png": make_steel,
        "manila.png": lambda: make_card("manila", (226, 199, 148), 301),
        "mint.png": lambda: make_card("mint", (200, 224, 196), 331),
    }
    out = []
    for name, fn in jobs.items():
        p = PREP / name
        out.append(p if (p.exists() and not force) else fn())
    return out


if __name__ == "__main__":
    for p in make(force="--force" in sys.argv):
        print(p)
