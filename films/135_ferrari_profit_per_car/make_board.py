"""The textures and sprites of this film: THE ROSSO ATELIER AT NIGHT. scene.py draws the cars, the dials, the chips,
the planner and every word; this file makes the surfaces and the one big repeated picture (all tiled or placed with
drawImageRect, never an image shader).

Writes (once; --force redoes it) into assets/prep/:
  carbon.png   a 2x2 twill carbon-fibre weave under clear coat (RGB, seamless): 8 x 8 tows per tile, warp and weft
               catching the light differently (the checker that runs on the diagonal), fibre striations, a faint
               clear-coat mottle. 512 px = CARBON_W world px.
  alu.png      brushed aluminium (RGB, seamless): fine horizontal brush lines, a slow sheen. 512 px = ALU_W world px.
  leather.png  pebbled leather grain, neutral grey (RGB, seamless; scene tints it). 256 px = LEATHER_W world px.
  cars.png     THE YEAR'S CARS: 13,752 cells of tiny red car icons, GRID_COLS x GRID_ROWS (RGBA); the 112 cells of the
               GAP block (8 rows x 14 columns, bottom right) are left as empty slots (scene.py draws those 112 icons
               itself so they can go hollow on cue): 13,640 + 112 = 13,752.
               One cell = CELL_W x CELL_H px = world px (scene.py scales it).

    python3 films/135_ferrari_profit_per_car/make_board.py [--force] [name ...]
"""
import math
import pathlib
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"
sys.path.insert(0, str(HERE))
import facts as F                                                                # noqa: E402

CARBON_W = 520.0                 # world px per carbon tile (8 tows -> a tow is 65 world px)
ALU_W = 1400.0
LEATHER_W = 700.0

# ---------------------------------------------------------------- the production board (true scale: 1 icon = 1 car)
GRID_COLS, GRID_ROWS = 72, 191
assert GRID_COLS * GRID_ROWS == F.SHIP_2024                     # 13,752 cells: every car of 2024
CELL_W, CELL_H = 40, 14                                          # px = world px
ICON_K = 0.90                                                     # icon length / cell width
GAP_FIRST = F.SHIP_2025
GAP_ROWS, GAP_COLS = 8, 14                                       # the 112 that go hollow: a block in the bottom-right corner
GAP = {(r, c) for r in range(GRID_ROWS - GAP_ROWS, GRID_ROWS) for c in range(GRID_COLS - GAP_COLS, GRID_COLS)}
assert len(GAP) == F.SHIP_DIFF == 112 and GRID_COLS * GRID_ROWS - len(GAP) == F.SHIP_2025

# ---------------------------------------------------------------- the car (side profile, nose left, generic: no badge)
# x: 0 (nose) .. 1 (tail); y: 0 = ground, negative = up (y grows down like the world). Height about 0.26 of length.
CAR_BODY = [(0.000, -0.086), (0.010, -0.101), (0.050, -0.113), (0.120, -0.129), (0.200, -0.150), (0.290, -0.160),
            (0.330, -0.170), (0.420, -0.232), (0.480, -0.250), (0.560, -0.253), (0.640, -0.237), (0.740, -0.206),
            (0.800, -0.193), (0.900, -0.181), (0.968, -0.173), (0.994, -0.178), (1.000, -0.160), (0.998, -0.110),
            (0.985, -0.060), (0.940, -0.045), (0.880, -0.044), (0.120, -0.044), (0.040, -0.048), (0.012, -0.063)]
CAR_GLASS = [(0.338, -0.176), (0.421, -0.227), (0.481, -0.244), (0.560, -0.247), (0.632, -0.232), (0.700, -0.205),
             (0.662, -0.193), (0.432, -0.190)]
CAR_INTAKE = [(0.618, -0.152), (0.690, -0.172), (0.708, -0.128), (0.684, -0.100), (0.640, -0.106)]
CAR_WHEELS = [(0.195, -0.077), (0.795, -0.077)]                 # tyre centres
TYRE_R, RIM_R, WELL_R = 0.077, 0.055, 0.089
CAR_H = 0.262


def smooth(pts, n=6, closed=True):
    """Catmull-Rom through the points (a closed outline): returns a denser list."""
    out = []
    m = len(pts)
    rng = range(m) if closed else range(m - 1)
    for i in rng:
        p0, p1, p2, p3 = pts[(i - 1) % m], pts[i], pts[(i + 1) % m], pts[(i + 2) % m]
        for k in range(n):
            t = k / n
            t2, t3 = t * t, t * t * t
            out.append(tuple(0.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t2
                                    + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t3) for j in range(2)))
    return out


def pnoise(h, w, sy, sx, seed):
    """Periodic (tileable) noise, unit std: sy / sx = cut-off in cycles across the tile."""
    rng = np.random.default_rng(seed)
    n = rng.standard_normal((h, w))
    fy = np.fft.fftfreq(h)[:, None] * h / sy
    fx = np.fft.fftfreq(w)[None, :] * w / sx
    out = np.real(np.fft.ifft2(np.fft.fft2(n) * np.exp(-(fx ** 2 + fy ** 2))))
    return ((out - out.mean()) / (out.std() + 1e-9)).astype(np.float32)


def _save(img, name, mode="RGB"):
    PREP.mkdir(parents=True, exist_ok=True)
    out = PREP / name
    tmp = out.with_suffix(".tmp.png")
    Image.fromarray(img, mode).save(tmp)
    tmp.replace(out)                                   # atomic: render workers may call make() at once
    return out


# ------------------------------------------------------------------ carbon fibre (2x2 twill)
def make_carbon(n=512, tows=8, seed=11):
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    tw = n / tows
    ci, cj = np.floor(xx / tw).astype(int), np.floor(yy / tw).astype(int)
    u, v = (xx % tw) / tw, (yy % tw) / tw                     # position inside a cell
    warp_top = ((ci + cj) % 4) < 2                            # 2x2 twill: the diagonal steps one tow a row
    # a tow is a flattened bundle: bright along its middle, darker at its edges, with a gap between bundles
    across_w = np.where(warp_top, u, v)                       # across the visible tow
    along_w = np.where(warp_top, v, u)
    edge = np.clip(1 - ((across_w - 0.5) / 0.5) ** 2, 0, 1) ** 0.6
    # the crimp: a tow dips where it goes under -> darker at the ends of each float (2 cells long)
    float_pos = np.where(warp_top, ((cj - ci) % 4 + v) / 2.0, ((ci - cj + 2) % 4 + u) / 2.0)
    crimp = 0.75 + 0.25 * np.sin(np.clip(float_pos, 0, 1) * math.pi)
    # anisotropic sheen: warp catches the light more than weft (the twill checker)
    sheen = np.where(warp_top, 1.0, 0.52)
    fib = 0.10 * np.where(warp_top, pnoise(n, n, 2, 160, seed), pnoise(n, n, 160, 2, seed + 1))
    v_ = 0.055 + 0.17 * sheen * edge * crimp * (1 + fib)
    v_ += 0.012 * pnoise(n, n, 5, 5, seed + 2)                 # clear-coat mottle
    rgb = np.stack([v_ * 0.96, v_ * 0.99, v_ * 1.06], -1)
    return _save((np.clip(rgb, 0, 1) * 255).astype(np.uint8), "carbon.png")


# ------------------------------------------------------------------ brushed aluminium
def make_alu(n=512, seed=21):
    brush = 0.05 * pnoise(n, n, 400, 2, seed) + 0.03 * pnoise(n, n, 120, 1, seed + 1)
    slow = 0.04 * pnoise(n, n, 2, 1.5, seed + 2)
    v = 0.70 + brush + slow
    rgb = np.stack([v * 0.97, v * 0.99, v * 1.02], -1)
    return _save((np.clip(rgb, 0, 1) * 255).astype(np.uint8), "alu.png")


# ------------------------------------------------------------------ leather grain
def make_leather(n=256, seed=31):
    rng = np.random.default_rng(seed)
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    cells = np.full((n, n), 9.0, np.float32)
    pts = rng.uniform(0, n, (420, 2))
    for px, py in pts:
        dx = (xx - px + n / 2) % n - n / 2
        dy = (yy - py + n / 2) % n - n / 2
        cells = np.minimum(cells, np.sqrt(dx * dx + dy * dy) / 7.0)
    peb = np.clip(1 - cells, 0, 1) ** 0.7
    v = 0.55 + 0.25 * peb + 0.05 * pnoise(n, n, 6, 6, seed + 1)
    return _save((np.clip(np.stack([v, v, v], -1), 0, 1) * 255).astype(np.uint8), "leather.png")


# ------------------------------------------------------------------ the year's cars
def car_poly(x0, y0, length):
    """The car outline (smoothed) placed with its nose at x0 and the ground at y0."""
    return [(x0 + px * length, y0 + py * length) for px, py in smooth(CAR_BODY, 4)]


def draw_icon(d, cx, cy, length, body, glass, tyre, ss):
    x0, y0 = cx - length / 2, cy + CAR_H * length / 2
    d.polygon([(x * ss, y * ss) for x, y in car_poly(x0, y0, length)], fill=body)
    d.polygon([((x0 + px * length) * ss, (y0 + py * length) * ss) for px, py in CAR_GLASS], fill=glass)
    for wx, wy in CAR_WHEELS:
        r = TYRE_R * length * ss
        X, Y = (x0 + wx * length) * ss, (y0 + wy * length) * ss
        d.ellipse([X - r, Y - r, X + r, Y + r], fill=tyre)


def make_cars(ss=4):
    W, H = GRID_COLS * CELL_W, GRID_ROWS * CELL_H
    big = Image.new("RGBA", (W * ss, H * ss), (0, 0, 0, 0))
    d = ImageDraw.Draw(big)
    rng = np.random.default_rng(5)
    for k in range(F.SHIP_2024):
        r, c = divmod(k, GRID_COLS)
        if (r, c) in GAP:
            continue
        cx, cy = (c + 0.5) * CELL_W, (r + 0.5) * CELL_H
        g = rng.uniform(0.86, 1.08)
        body = (int(min(255, 236 * g)), int(34 * g), int(36 * g), 255)
        draw_icon(d, cx, cy, CELL_W * ICON_K, body, (70, 30, 34, 255), (10, 9, 9, 255), ss)
    for (r, c) in sorted(GAP):                                  # the 112: empty slots (a faint outline)
        cx, cy = (c + 0.5) * CELL_W, (r + 0.5) * CELL_H
        x0, y0 = cx - CELL_W * ICON_K / 2, cy + CAR_H * CELL_W * ICON_K / 2
        d.polygon([(x * ss, y * ss) for x, y in car_poly(x0, y0, CELL_W * ICON_K)], fill=(255, 255, 255, 22))
    im = big.resize((W, H), Image.LANCZOS)
    PREP.mkdir(parents=True, exist_ok=True)
    tmp = PREP / "cars.tmp.png"
    im.save(tmp)
    tmp.replace(PREP / "cars.png")


def make(force=False, only=()):
    jobs = {"carbon.png": make_carbon, "alu.png": make_alu, "leather.png": make_leather, "cars.png": make_cars}
    for name, fn in jobs.items():
        if only and name.split(".")[0] not in only:
            continue
        if force or not (PREP / name).exists():
            fn()


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    make(force="--force" in sys.argv, only=tuple(args))
    print("assets/prep:", sorted(p.name for p in PREP.glob("*.png")))
