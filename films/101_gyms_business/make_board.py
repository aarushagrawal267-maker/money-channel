"""The board of this film: THE CLUB FLOOR AFTER HOURS, seen from straight above. Black recycled-rubber gym flooring
laid in square interlocking tiles: grey and a few blue-grey rubber flecks, a soft mottle, the hairline seams between
tiles, pale shoe scuffs and a few smudges of lifting chalk. Everything else on it belongs to a gym floor: painted
lettering, chalk, white athletic tape, a strip of sled turf, weight plates and a clipboard.

Writes three images into assets/prep/ (once; --force redoes them):
  rubber.png  the board: a seamless 1024 px tile (2458 world px at the engine's board tile), 2 x 2 floor tiles
  turf.png    seamless 512 px artificial turf (blades and the rubber infill showing through), tiled by the Turf item
  dust.png    seamless 512 px chalk-dust mask (alpha), tiled over chalk strokes so they read as chalk, not paint

    python3 films/101_gyms_business/make_board.py [--force]
"""
import pathlib
import sys

import numpy as np
from PIL import Image, ImageFilter

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"
SKILL = HERE.parents[1] / ".claude" / "skills" / "cinematic-film" / "scripts"
BASE = np.array([25, 26, 28], np.float32)          # black rubber under a cool overhead light
TILE = 512                                          # one floor tile (texture px) = 1229 world px


def _noise(size, scale, seed):
    sys.path.insert(0, str(SKILL))
    from prep_assets import tile_noise
    return tile_noise(size, scale, seed)


def _wrap_blur(a, r):
    n0, n1 = a.shape
    big = np.tile(a, (3, 3))
    lo, hi = float(big.min()), float(big.max())
    u8 = ((big - lo) / max(1e-6, hi - lo) * 255).astype(np.uint8)
    b = np.asarray(Image.fromarray(u8).filter(ImageFilter.GaussianBlur(r)), np.float32) / 255 * (hi - lo) + lo
    return b[n0:2 * n0, n1:2 * n1]


def _save(img, name):
    PREP.mkdir(parents=True, exist_ok=True)
    out = PREP / name
    tmp = out.with_suffix(".tmp.png")
    Image.fromarray(img).save(tmp)
    tmp.replace(out)                                 # atomic: render workers may call make() at once
    return out


def make_rubber(size=1024):
    rng = np.random.default_rng(101)
    yy, xx = np.mgrid[0:size, 0:size].astype(np.float32)
    # soft mottle of the rubber and a faint sheen that varies tile by tile
    v = 0.05 * _noise(size, 3, 11) + 0.03 * _noise(size, 10, 12) + 0.02 * _noise(size, 60, 13)
    ti = (xx // TILE).astype(int) + 3 * (yy // TILE).astype(int)
    v += rng.normal(0, 0.035, 16)[ti % 16]
    img = np.repeat(BASE[None, None, :], size, 0).repeat(size, 1) * (1 + v[..., None])
    # rubber flecks (EPDM granules): mostly grey, some lighter, a few blue-grey; irregular 1-3 px bits
    fl = np.zeros((size, size), np.float32)
    col = np.zeros((size, size, 3), np.float32)
    n = 52000
    xs, ys = rng.integers(0, size, n), rng.integers(0, size, n)
    kind = rng.choice(3, n, p=[0.74, 0.12, 0.14])
    palette = np.array([[52, 53, 56], [76, 77, 80], [44, 54, 72]], np.float32)
    shade = rng.uniform(0.75, 1.15, n)
    for dx, dy, p in ((0, 0, 1.0), (1, 0, 0.55), (0, 1, 0.55), (1, 1, 0.3), (-1, 0, 0.25)):
        keep = rng.random(n) < p
        yi, xi = (ys[keep] + dy) % size, (xs[keep] + dx) % size
        fl[yi, xi] = 1.0
        col[yi, xi] = palette[kind[keep]] * shade[keep, None]
    soft = _wrap_blur(fl, 0.6)
    soft = np.clip(soft / max(1e-6, soft.max()) * 1.4, 0, 1)
    img = img * (1 - soft[..., None] * 0.85) + col * soft[..., None] * 0.85
    # seams between tiles: a hairline dark gap with a faint light edge (the bevel)
    mx, my = xx % TILE, yy % TILE
    dxs, dys = np.minimum(mx, TILE - mx), np.minimum(my, TILE - my)
    seam = np.exp(-(dxs / 0.9) ** 2) + np.exp(-(dys / 0.9) ** 2)
    bevel = np.exp(-((mx - 2.2) / 1.0) ** 2) + np.exp(-((my - 2.2) / 1.0) ** 2)
    img *= (1 - 0.55 * np.clip(seam, 0, 1))[..., None]
    img += (9 * np.clip(bevel, 0, 1))[..., None]
    # pale shoe scuffs: short soft arcs
    sc = np.zeros((size, size), np.float32)
    for _ in range(26):
        cx, cy = rng.uniform(0, size, 2)
        r = rng.uniform(25, 90)
        a0 = rng.uniform(0, 2 * np.pi)
        for a in np.linspace(a0, a0 + rng.uniform(0.4, 1.1), 60):
            x, y = int(cx + r * np.cos(a)) % size, int(cy + r * np.sin(a)) % size
            sc[y, x] += 1
    sc = _wrap_blur(sc, 1.6)
    sc = sc / max(1e-6, sc.max())
    img += (10 * sc)[..., None] * np.array([1.0, 1.0, 1.03])
    # a few faint smudges of lifting chalk (white, very soft)
    ch = np.zeros((size, size), np.float32)
    for _ in range(5):
        cx, cy = rng.integers(0, size, 2)
        ch[cy, cx] = 1
    ch = _wrap_blur(ch, 22)
    ch = ch / max(1e-6, ch.max()) * np.clip(0.6 + 0.4 * _noise(size, 30, 14), 0, 1)
    img += (13 * ch)[..., None]
    return _save(img.clip(0, 255).astype(np.uint8), "rubber.png")


def make_turf(size=512):
    rng = np.random.default_rng(202)
    base = np.array([34, 104, 52], np.float32)
    v = 0.10 * _noise(size, 6, 21) + 0.05 * _noise(size, 30, 22)
    img = np.repeat(base[None, None, :], size, 0).repeat(size, 1) * (1 + v[..., None])
    # blades: thousands of short strokes leaning one way, lighter tips, darker roots
    bl = np.zeros((size, size), np.float32)
    dk = np.zeros((size, size), np.float32)
    for _ in range(16000):
        x, y = rng.uniform(0, size, 2)
        ln = rng.uniform(4, 10)
        ang = rng.normal(-1.25, 0.35)
        for s in np.linspace(0, 1, 6):
            xi, yi = int(x + s * ln * np.cos(ang)) % size, int(y + s * ln * np.sin(ang)) % size
            bl[yi, xi] += s
        dk[int(y) % size, int(x) % size] += 1
    bl = _wrap_blur(bl, 0.5); dk = _wrap_blur(dk, 0.7)
    img *= (1 + 0.55 * np.clip(bl / bl.max() * 2.2, 0, 1) - 0.45 * np.clip(dk / dk.max() * 2.5, 0, 1))[..., None]
    # black rubber infill showing between blades
    inf = (rng.random((size, size)) > 0.985).astype(np.float32)
    inf = _wrap_blur(inf, 0.6)
    img *= (1 - 0.6 * np.clip(inf / inf.max(), 0, 1))[..., None]
    return _save(img.clip(0, 255).astype(np.uint8), "turf.png")


def make_dust(size=512):
    """Alpha mask: mostly opaque with fine voids and streaks, the way chalk drags over rubber."""
    rng = np.random.default_rng(303)
    v = 0.92 + 0.08 * _noise(size, 160, 31) + 0.06 * _noise(size, 300, 32)
    streak = np.zeros((size, size), np.float32)
    for _ in range(700):
        x, y = rng.integers(0, size, 2)
        ln = rng.integers(5, 20)
        for k in range(ln):
            streak[y % size, (x + k) % size] += 1
    v -= 0.3 * np.clip(_wrap_blur(streak, 0.5), 0, 1)
    v += 0.05 * rng.standard_normal((size, size))
    a = np.clip((v - 0.3) * 1.6, 0, 1)
    out = np.zeros((size, size, 4), np.uint8)
    out[..., :3] = 255
    out[..., 3] = (a * 255).astype(np.uint8)
    return _save(out, "dust.png")


def make(force=False):
    outs = []
    for name, fn in (("rubber.png", make_rubber), ("turf.png", make_turf), ("dust.png", make_dust)):
        p = PREP / name
        outs.append(p if (p.exists() and not force) else fn())
    return outs


if __name__ == "__main__":
    for p in make(force="--force" in sys.argv):
        print(p)
