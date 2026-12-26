"""The textures of this film: THE PROPAGATION HOUSE AT NIGHT. scene.py draws the benches, trays, seedlings, the seed
packet, plant labels and every printed word; this file makes the surfaces (all tiled or placed with drawImageRect,
never an image shader).

Writes (once; --force redoes it) into assets/prep/:
  floor.png   the glasshouse floor between the benches (RGB, seamless): dark damp concrete, fine aggregate, wet
              patches. 1024 px = FLOOR_W world px.
  mesh.png    the bench tops (RGBA, seamless): galvanised expanded-metal mesh, diamond holes transparent.
              1024 px = MESH_W world px.
  cells.png   a block of plug-tray cells seen from above (RGB, seamless at the cell walls): black plastic walls with a
              lit top edge, tapered sides, peat with perlite in each cell. CELL_TX x CELL_TY cells, 128 px a cell.
  galv.png    galvanised steel (RGB, seamless): soft spangle patches. 1024 px = GALV_W world px.
  kraft.png   kraft paper (RGB, seamless): warm brown, fibres and specks. 1024 px = KRAFT_W world px.
  ink.png     print and stamp wear (RGBA, seamless, alpha = where ink did NOT take): used with kDstOut.
              1024 px = INK_W world px.
  seed.png    an atlas of N_SEED seedlings seen from above (RGBA), each SEED_PX square: two cotyledons on a short
              stem, soft shadow baked in, a little different each.

    python3 films/150_buffett_coke_dividend/make_board.py [--force] [name ...]
"""
import math
import pathlib
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

FLOOR_W = 3200.0
MESH_W = 1100.0
GALV_W = 2600.0
KRAFT_W = 2200.0
INK_W = 900.0
CELL_PX = 128
CELL_TX, CELL_TY = 10, 2           # cells per tile (50 x 26 cells = 5 x 13 tiles)
SEED_PX = 160
N_SEED = 8


def pnoise(h, w, sy, sx, seed):
    """Periodic (tileable) noise, unit std: sy / sx = cut-off in cycles across the tile."""
    rng = np.random.default_rng(seed)
    n = rng.standard_normal((h, w))
    fy = np.fft.fftfreq(h)[:, None] * h / sy
    fx = np.fft.fftfreq(w)[None, :] * w / sx
    out = np.real(np.fft.ifft2(np.fft.fft2(n) * np.exp(-(fx ** 2 + fy ** 2))))
    return ((out - out.mean()) / (out.std() + 1e-9)).astype(np.float32)


def _save(img, name, mode):
    PREP.mkdir(parents=True, exist_ok=True)
    out = PREP / name
    tmp = out.with_suffix(".tmp.png")
    Image.fromarray(img, mode).save(tmp)
    tmp.replace(out)                                   # atomic: render workers may call make() at once
    return out


def floor(n=1024):
    cloud = pnoise(n, n, 3.0, 3.0, 2)
    fine = pnoise(n, n, 160.0, 160.0, 3)
    agg = np.clip(pnoise(n, n, 90.0, 90.0, 4) - 1.4, 0, None)
    wet = np.clip(pnoise(n, n, 2.5, 2.5, 5) - 0.3, 0, None)
    v = 0.5 + 0.08 * cloud + 0.05 * fine + 0.10 * agg - 0.12 * wet
    v = np.clip(v, 0, 1)[..., None]
    base = np.array([26, 29, 31], np.float32)
    rgb = base * (0.55 + 0.9 * v)
    rgb += np.stack([wet * 4, wet * 2, wet * 9], -1)            # wet patches lean blue
    return _save(np.clip(rgb, 0, 255).astype(np.uint8), "floor.png", "RGB")


def mesh(n=1024, nx=6, ny=10):
    """Expanded metal: a diamond lattice of strands nx diamonds across, ny down (integer: seamless)."""
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    u = xx / n * nx
    v = yy / n * ny
    # diamond coordinates: distance to the lattice lines (two diagonal families)
    a = (u + v) % 1.0
    b = (u - v) % 1.0
    da = np.minimum(a, 1 - a)
    db = np.minimum(b, 1 - b)
    d = np.minimum(da, db)
    strand = np.clip((0.075 - d) / 0.03, 0, 1)
    # light from the top-left: the strand side facing it is brighter
    side = np.where(da < db, np.sign(0.5 - a), np.sign(0.5 - b))
    sheen = 0.78 + 0.22 * side + 0.06 * pnoise(n, n, 40.0, 40.0, 7)
    spec = np.clip(pnoise(n, n, 12.0, 12.0, 8), -2, 2) * 0.05
    g = np.clip(sheen + spec, 0.3, 1.2)
    img = np.zeros((n, n, 4), np.uint8)
    img[..., 0] = np.clip(150 * g, 0, 255)
    img[..., 1] = np.clip(156 * g, 0, 255)
    img[..., 2] = np.clip(160 * g, 0, 255)
    img[..., 3] = (strand * 255).astype(np.uint8)
    return _save(img, "mesh.png", "RGBA")


def cells():
    """CELL_TX x CELL_TY plug cells: black plastic walls on the tile edges, peat inside."""
    cp = CELL_PX
    w, h = CELL_TX * cp, CELL_TY * cp
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    lx = (xx % cp) / cp            # 0..1 inside a cell
    ly = (yy % cp) / cp
    peat_n = pnoise(h, w, 60.0, 60.0, 21)
    peat_c = pnoise(h, w, 8.0, 8.0, 22)
    rng = np.random.default_rng(23)
    perl = (rng.random((h, w)) ** 70) * 2.0
    perl = np.clip(np.asarray(Image.fromarray((np.clip(perl, 0, 1) * 255).astype(np.uint8)).filter(
        ImageFilter.MaxFilter(3)), np.float32) / 255.0, 0, 1)
    peat = np.stack([60 + 12 * peat_n + 7 * peat_c, 40 + 8 * peat_n + 4 * peat_c, 28 + 6 * peat_n + 3 * peat_c], -1)
    peat = peat * 0.92 + perl[..., None] * np.array([150, 146, 132]) * 0.45
    # the cell: a tapered square recess. wall = distance to the cell edge < 0.1; slope between 0.1 and 0.2
    d = np.minimum(np.minimum(lx, 1 - lx), np.minimum(ly, 1 - ly))
    top = d < 0.045                                     # the wall's top edge (catches the light)
    slope = (d >= 0.045) & (d < 0.16)
    k = np.clip((d - 0.045) / 0.115, 0, 1)
    plastic = np.array([22, 22, 24], np.float32)
    # inner walls: the one facing the light (bottom/right walls seen from above face up-left) a little lighter
    face = np.where(np.minimum(lx, ly) < np.minimum(1 - lx, 1 - ly), 0.7, 1.25)
    wall_rgb = plastic[None, None, :] * (0.8 + 0.5 * face[..., None]) * (1.0 - 0.35 * k[..., None])
    rgb = np.where(top[..., None], np.array([96, 96, 102], np.float32), wall_rgb)
    inner = d >= 0.16
    shadow = np.clip((0.26 - d) / 0.10, 0, 1)[..., None] * 0.5       # the peat darkens near the walls
    peat_s = peat * (1 - shadow)
    rgb = np.where(inner[..., None], peat_s, np.where(slope[..., None], wall_rgb * (1 - 0.3 * k[..., None]) +
                                                       peat * 0.25 * k[..., None], rgb))
    return _save(np.clip(rgb, 0, 255).astype(np.uint8), "cells.png", "RGB")


def galv(n=1024):
    rng = np.random.default_rng(51)
    # spangle: Voronoi-ish patches from coarse noise quantised into a few greys
    a = pnoise(n, n, 10.0, 10.0, 52)
    b = pnoise(n, n, 22.0, 22.0, 53)
    q = np.floor((a * 1.3 + b * 0.5) * 2.2) / 2.2
    fine = pnoise(n, n, 200.0, 200.0, 54)
    v = 0.62 + 0.05 * q + 0.02 * fine
    rgb = np.stack([v * 168, v * 172, v * 176], -1)
    rgb += rng.normal(0, 1.2, (n, n, 1))
    return _save(np.clip(rgb, 0, 255).astype(np.uint8), "galv.png", "RGB")


def kraft(n=1024):
    rng = np.random.default_rng(61)
    cloud = pnoise(n, n, 5.0, 5.0, 62)
    fib = pnoise(n, n, 300.0, 40.0, 63)          # fibres run along x
    fib2 = pnoise(n, n, 40.0, 300.0, 64)
    v = 0.0 + 0.03 * cloud + 0.035 * fib + 0.02 * fib2
    base = np.array([186, 146, 98], np.float32)
    rgb = base[None, None, :] * (1.0 + v[..., None])
    # specks
    for _ in range(1600):
        x, y = rng.integers(0, n, 2)
        k = rng.uniform(0.55, 0.85)
        rgb[y, x] *= k
    return _save(np.clip(rgb, 0, 255).astype(np.uint8), "kraft.png", "RGB")


def ink(n=1024):
    """Where printing ink did not take: fine speckle, a few larger voids, a soft uneven pressure."""
    rng = np.random.default_rng(41)
    sp = (rng.random((n, n)) ** 16).astype(np.float32)
    sp = np.clip(sp * 4.0, 0, 1)
    voids = np.clip(pnoise(n, n, 70.0, 70.0, 42) - 2.1, 0, 1) * 2.0
    press = np.clip(pnoise(n, n, 5.0, 5.0, 43) - 1.1, 0, 1) * 0.35
    a = np.clip(sp + voids + press, 0, 1)
    img = np.zeros((n, n, 4), np.uint8)
    img[..., :3] = 255
    img[..., 3] = (a * 255).astype(np.uint8)
    return _save(img, "ink.png", "RGBA")


def seed():
    """N_SEED seedlings from above, side by side: two oval cotyledons on a stem, a soft shadow below."""
    s = SEED_PX
    up = 4
    big = Image.new("RGBA", (s * N_SEED * up, s * up), (0, 0, 0, 0))
    rng = np.random.default_rng(71)
    for i in range(N_SEED):
        lay = Image.new("RGBA", (s * up, s * up), (0, 0, 0, 0))
        shadow = Image.new("RGBA", (s * up, s * up), (0, 0, 0, 0))
        dl, ds = ImageDraw.Draw(lay), ImageDraw.Draw(shadow)
        cx, cy = s * up / 2, s * up / 2
        ang = rng.uniform(0, math.pi)
        leaf_l = s * up * rng.uniform(0.25, 0.31)
        leaf_w = leaf_l * rng.uniform(0.66, 0.8)
        for sgn in (-1, 1):
            a = ang + (0 if sgn > 0 else math.pi) + rng.uniform(-0.18, 0.18)
            ex, ey = cx + math.cos(a) * leaf_l * 0.62, cy + math.sin(a) * leaf_l * 0.62
            # a leaf as a rotated ellipse polygon
            pts = []
            for k in range(48):
                th = 2 * math.pi * k / 48
                px, py = math.cos(th) * leaf_l * 0.62, math.sin(th) * leaf_w * 0.5
                pts.append((ex + px * math.cos(a) - py * math.sin(a), ey + px * math.sin(a) + py * math.cos(a)))
            ds.polygon([(x + s * up * 0.05, y + s * up * 0.07) for x, y in pts], fill=(0, 0, 0, 150))
            g = rng.uniform(0.9, 1.1)
            dl.polygon(pts, fill=(int(104 * g), int(214 * g), int(70 * g), 255))
            # lit half and the midrib
            hx, hy = ex - math.sin(a) * leaf_w * 0.12, ey + math.cos(a) * leaf_w * 0.12
            pts2 = []
            for k in range(48):
                th = 2 * math.pi * k / 48
                px, py = math.cos(th) * leaf_l * 0.5, math.sin(th) * leaf_w * 0.28
                pts2.append((hx + px * math.cos(a) - py * math.sin(a), hy + px * math.sin(a) + py * math.cos(a)))
            dl.polygon(pts2, fill=(int(168 * g), int(246 * g), int(112 * g), 215))
            dl.line([(cx, cy), (ex + math.cos(a) * leaf_l * 0.5, ey + math.sin(a) * leaf_l * 0.5)],
                    fill=(70, 150, 56, 220), width=max(2, int(s * up * 0.012)))
        r = s * up * 0.035
        dl.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(200, 236, 150, 255))
        shadow = shadow.filter(ImageFilter.GaussianBlur(s * up * 0.03))
        comb = Image.alpha_composite(shadow, lay)
        big.alpha_composite(comb, (i * s * up, 0))
    big = big.resize((s * N_SEED, s), Image.LANCZOS)
    return _save(np.asarray(big), "seed.png", "RGBA")


MAKERS = {"floor.png": floor, "mesh.png": mesh, "cells.png": cells, "galv.png": galv, "kraft.png": kraft,
          "ink.png": ink, "seed.png": seed}


def make(force=False, names=None):
    for name, fn in MAKERS.items():
        if names and name not in names:
            continue
        if force or not (PREP / name).exists():
            fn()


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    make("--force" in sys.argv, [a if a.endswith(".png") else a + ".png" for a in args] or None)
    print("textures in", PREP)
