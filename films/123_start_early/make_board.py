"""The textures of this film: THE ORGAN LOFT. A pipe-organ facade in a dark hall: a carved walnut case, gilded
fretwork, pipes of gold leaf, polished tin and spotted metal, ivory plates, an oxblood wall with a faded gilt stencil.
scene.py draws the case, the pipes, the console and every sign; this file makes the seamless textures they are
painted with (all tile with drawImageRect, never an image shader).

Writes (once; --force redoes it) into assets/prep/:
  wood.png   dark walnut, vertical grain and figure, 1024 x 2048 px = 2048 x 4096 world px
  wall.png   oxblood plaster with a worn gilt stencil diaper (lozenges, quatrefoils), 1024 px = 2048 world px
  spot.png   organ "spotted metal" (tin-lead alloy, the pipe feet), 512 px = 512 world px
  gild.png   gold-leaf modulation (leaf seams, crackle, burnish; grey, used with multiply), 512 px = 1024 world px
  tin.png    polished tin, fine vertical brushing (grey, multiply), 512 px = 512 world px
  fret.png   gilded pierced tracery band (circles, quatrefoils, pointed arches; alpha), 2048 x 384 px = 4096 x 768 world
  ivory.png  warm ivory with faint grain (plates, knob faces), 512 px = 1024 world px

    python3 films/123_start_early/make_board.py [--force] [name ...]
"""
import pathlib
import sys

import numpy as np
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

WOOD_W, WOOD_H = 2048.0, 4096.0       # world px of one wood tile
WALL_W = 2048.0
SPOT_W = 512.0
GILD_W = 1024.0
TIN_W = 512.0
FRET_W, FRET_H = 4096.0, 768.0
IVORY_W = 1024.0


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


def make_wood(w=1024, h=2048):
    """Walnut: vertical grain lines that wander, darker late-wood bands, pores, a soft figure, oiled warmth."""
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    warp = pnoise(h, w, 2.0, 3.0, 11) * 34 + pnoise(h, w, 6.0, 10.0, 12) * 9
    u = (xx + warp) / w * 2 * np.pi
    rings = np.zeros((h, w), np.float32)
    for k, a in ((23, 1.0), (41, 0.55), (67, 0.3)):
        rings += a * np.sin(u * k + pnoise(h, w, 1.5, 2.0, 13 + k) * 0.9)
    late = np.clip(rings / 1.85, -1, 1)
    late = (late + 1) / 2                                # 0..1, 1 = dark late wood
    pores = np.clip(pnoise(h, w, 60, 400, 14), 0, None)
    figure = pnoise(h, w, 4, 4, 15)
    base = np.array([66, 40, 26], np.float32)
    img = base * (1.0 - 0.34 * late[..., None] ** 1.6)
    img *= (1 + 0.10 * figure[..., None])
    img *= (1 - 0.10 * pores[..., None])
    img += np.array([10, 5, 1], np.float32) * np.clip(pnoise(h, w, 3, 12, 16), 0, None)[..., None]
    img *= (1 + 0.04 * pnoise(h, w, 300, 600, 17)[..., None])
    return _save(img.clip(0, 255).astype(np.uint8), "wood.png")


def make_wall(n=1024):
    """Oxblood plaster; a gilt stencil diaper (lozenge grid, a quatrefoil in every lozenge, dots at the crossings),
    faded and rubbed through to the plaster."""
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    plaster = np.array([50, 19, 22], np.float32) * (1 + 0.10 * pnoise(n, n, 6, 6, 21)[..., None]
                                                    + 0.05 * pnoise(n, n, 60, 60, 22)[..., None])
    cell = n / 4.0                                        # 4 lozenges across the tile
    a = (xx + yy) / cell
    b = (xx - yy) / cell
    da = np.abs(a - np.round(a)) * cell / np.sqrt(2)
    db = np.abs(b - np.round(b)) * cell / np.sqrt(2)
    lines = np.clip(1.6 - np.minimum(da, db) / 2.2, 0, 1)
    # lozenge centres: a and b both at .5
    ca = (np.floor(a) + 0.5) * cell
    cb = (np.floor(b) + 0.5) * cell
    cx = (ca + cb) / 2
    cy = (ca - cb) / 2
    dx, dy = xx - cx, yy - cy
    quat = np.zeros_like(xx)
    r0 = cell * 0.11
    for ox, oy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        d = np.hypot(dx - ox * r0, dy - oy * r0)
        quat = np.maximum(quat, np.clip((r0 * 1.05 - d) / 2.0, 0, 1))
    hole = np.clip((r0 * 0.45 - np.hypot(dx, dy)) / 2.0, 0, 1)
    quat = np.clip(quat - hole, 0, 1)
    # dots on the crossings
    ia, ib = np.round(a) * cell, np.round(b) * cell
    px, py = (ia + ib) / 2, (ia - ib) / 2
    dots = np.clip((cell * 0.045 - np.hypot(xx - px, yy - py)) / 2.0, 0, 1)
    sten = np.clip(lines * 0.8 + quat + dots, 0, 1)
    wear = np.clip(0.55 + 0.45 * pnoise(n, n, 10, 10, 23) + 0.25 * pnoise(n, n, 50, 50, 24), 0, 1)
    gold = np.array([150, 108, 54], np.float32)
    img = plaster * (1 - 0.42 * sten[..., None] * wear[..., None]) + gold * (0.42 * sten[..., None] * wear[..., None])
    img *= (1 - 0.16 * np.clip(pnoise(n, n, 2, 14, 25), 0, None)[..., None])   # damp streaks
    return _save(img.clip(0, 255).astype(np.uint8), "wall.png")


def make_spot(n=512):
    """Spotted metal: a dull grey tin-lead skin with the alloy's lighter crystalline spots, each with a darker rim."""
    rng = np.random.default_rng(31)
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    base = np.array([112, 110, 106], np.float32) * (1 + 0.06 * pnoise(n, n, 8, 8, 32)[..., None])
    spots = np.zeros((n, n), np.float32)
    rim = np.zeros((n, n), np.float32)
    for _ in range(260):
        cx, cy = rng.uniform(0, n, 2)
        r = rng.uniform(5, 26) * (1.6 if rng.random() < 0.15 else 1.0)
        dx = (xx - cx + n / 2) % n - n / 2
        dy = (yy - cy + n / 2) % n - n / 2
        d = np.hypot(dx, dy * 1.1) / r
        spots = np.maximum(spots, np.clip((1 - d) * 3, 0, 1) * rng.uniform(0.5, 1.0))
        rim = np.maximum(rim, np.exp(-((d - 1.0) / 0.12) ** 2) * 0.6)
    lobe = np.clip(pnoise(n, n, 40, 40, 33), 0, None) * 0.2
    img = base * (1 - 0.18 * rim[..., None]) + np.array([60, 58, 52], np.float32) * (spots + lobe)[..., None]
    img *= (1 + 0.05 * pnoise(n, n, 200, 200, 34)[..., None])
    return _save(img.clip(0, 255).astype(np.uint8), "spot.png")


def make_gild(n=512):
    """Gold leaf as a grey multiplier: square leaves laid in rows (seams), fine crackle, burnished patches."""
    rng = np.random.default_rng(41)
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    leaf = n / 4.0
    row = np.floor(yy / leaf)
    off = (row % 2) * leaf * 0.43 + rng.uniform(0, 8)
    sx = ((xx + off) % leaf)
    sy = (yy % leaf)
    seam = np.exp(-np.minimum(sx, leaf - sx) / 1.4) + np.exp(-np.minimum(sy, leaf - sy) / 1.4)
    leaf_id = (np.floor((xx + off) / leaf) + 7 * row) % 16
    tone = rng.uniform(0.94, 1.04, 16)[leaf_id.astype(int)]
    crack = np.clip(np.abs(pnoise(n, n, 30, 30, 42)) < 0.035, 0, 1).astype(np.float32)
    burn = pnoise(n, n, 3, 3, 43)
    g = 232 * tone * (1 + 0.05 * burn) * (1 - 0.05 * seam) * (1 - 0.12 * crack)
    g += 8 * np.clip(pnoise(n, n, 100, 100, 44), -1, 1)
    img = np.repeat(g.clip(0, 255)[..., None], 3, -1).astype(np.uint8)
    return _save(img, "gild.png")


def make_tin(n=512):
    """Polished tin as a grey multiplier: fine vertical brushing and a few long soft streaks."""
    g = 228 + 9 * pnoise(n, n, 2, 160, 51) + 6 * pnoise(n, n, 1.5, 30, 52) + 3 * pnoise(n, n, 50, 50, 53)
    img = np.repeat(g.clip(0, 255)[..., None], 3, -1).astype(np.uint8)
    return _save(img, "tin.png")


def make_fret(w=2048, h=384):
    """Pierced gilded tracery for the pipe shades: top and bottom rails, a row of circles each holding a quatrefoil,
    pointed arches between them, carved relief lit from the upper left (alpha = the wood that is there)."""
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    m = np.zeros((h, w), np.float32)
    rail = 34.0
    m = np.maximum(m, (yy < rail).astype(np.float32))
    m = np.maximum(m, (yy > h - rail).astype(np.float32))
    pitch = w / 8.0                                       # 8 roundels across (tileable)
    cy = h / 2
    R = (h - 2 * rail) * 0.42
    t = 15.0
    cxs = (np.floor(xx / pitch) + 0.5) * pitch
    dx, dy = xx - cxs, yy - cy
    d = np.hypot(dx, dy)
    ring = np.clip(1 - np.abs(d - R) / t, 0, 1)
    m = np.maximum(m, ring)
    rq = R * 0.36
    for ox, oy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        dq = np.hypot(dx - ox * rq * 0.95, dy - oy * rq * 0.95)
        m = np.maximum(m, np.clip(1 - np.abs(dq - rq) / (t * 0.8), 0, 1) * (d < R))
    m = np.maximum(m, np.clip(1 - d / (rq * 0.35), 0, 1))
    # pointed arches between roundels (two arcs meeting at a point), and the spandrel stems
    ex = (xx % pitch) - pitch                             # distance to the boundary between roundels (negative side)
    ex = np.where(np.abs(ex) > pitch / 2, (xx % pitch), ex)
    for s in (-1, 1):
        ac = np.hypot(ex - s * pitch * 0.22, yy - (h - rail)) - pitch * 0.30
        m = np.maximum(m, np.clip(1 - np.abs(ac) / (t * 0.9), 0, 1) * (yy > cy - 10) * (np.abs(ex) < pitch * 0.32))
    m = np.maximum(m, np.clip(1 - np.abs(ex) / 9.0, 0, 1) * (np.abs(yy - cy) < R * 0.2))
    m = blur(m, 0.7).clip(0, 1)
    hgt = blur(m, 4.0)
    gy, gx = np.gradient(hgt)
    shade = np.clip(0.78 - 6.0 * (gx * 0.6 + gy * 0.8), 0.25, 1.35)
    gold = np.array([206, 160, 72], np.float32)
    img = gold * shade[..., None] * (1 + 0.06 * pnoise(h, w, 40, 160, 61)[..., None])
    img += np.array([60, 50, 30], np.float32) * np.clip(shade - 1.05, 0, None)[..., None] * 3
    out = np.zeros((h, w, 4), np.uint8)
    out[..., :3] = img.clip(0, 255).astype(np.uint8)
    out[..., 3] = (np.clip(m * 1.4, 0, 1) * 255).astype(np.uint8)
    return _save(out, "fret.png", "RGBA")


def make_ivory(n=512):
    """Warm ivory: faint parallel grain, a slight yellowing, tiny dark flecks."""
    g = pnoise(n, n, 120, 3, 71)
    img = np.array([234, 224, 198], np.float32) * (1 + 0.025 * g[..., None] + 0.02 * pnoise(n, n, 5, 5, 72)[..., None])
    fl = np.clip(pnoise(n, n, 250, 250, 73) - 3.1, 0, 1)
    img *= (1 - 0.4 * fl[..., None])
    return _save(img.clip(0, 255).astype(np.uint8), "ivory.png")


MAKERS = {"wood": make_wood, "wall": make_wall, "spot": make_spot, "gild": make_gild, "tin": make_tin,
          "fret": make_fret, "ivory": make_ivory}


def make(force=False, names=None):
    for name, fn in MAKERS.items():
        if names and name not in names:
            continue
        if force or not (PREP / f"{name}.png").exists():
            fn()


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("-")]
    make(force="--force" in sys.argv, names=args or None)
    print("textures in", PREP)
