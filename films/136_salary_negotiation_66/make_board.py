"""The textures and sprites of this film: THE NIGHT BRICKYARD. scene.py draws the piers, the pallet, the boards, the
scaffold, the lamps and every word; this file makes the surfaces (all tiled or placed with drawImageRect, never an
image shader).

Writes (once; --force redoes it) into assets/prep/:
  wall.png      the yard's back wall at night (RGB, seamless): old red brick in running bond, 4 bricks x 12 courses a
                tile, every brick its own clay colour (some sooted, some pale), sandy face, raked mortar joints with
                a shadow under each course. 1024 px = WALL_W world px.
  plywood.png   a sheet of construction plywood (RGB, seamless): pale birch face veneer, long soft grain, a few
                darker streaks. 512 px = PLY_W world px.
  concrete.png  board-formed concrete (RGB, seamless): grey with pores and a faint form-board grain. 512 px =
                CONC_W world px.
  brick.png     ONE hero brick face (RGBA): pale neutral clay, sandy grain, chipped arrises, a lit top edge and a
                shaded bottom edge; scene.py tints it (yellow paint, concrete grey, gold) per brick.
  header.png    ONE hero brick seen end-on (the pallet face), same finish.

    python3 films/136_salary_negotiation_66/make_board.py [--force] [name ...]
"""
import math
import pathlib
import sys

import numpy as np
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

WALL_W = 1800.0                 # world px per wall tile (4 bricks across -> a brick is 450 world px with its joint)
PLY_W = 1500.0
CONC_W = 1100.0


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


# ------------------------------------------------------------------ the back wall (old red brick, night)
def make_wall(w=1024, courses=12, across=4, seed=3):
    h = int(round(w / across * courses * 0.30))        # a brick pitch is 256 px, a course 76.8 -> 922 px
    h = courses * (h // courses)
    ch = h / courses
    bw = w / across
    joint = 9.0
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    row = np.floor(yy / ch).astype(int)
    off = np.where(row % 2 == 1, bw / 2, 0.0)
    xs = (xx + off) % w
    col = np.floor(xs / bw).astype(int)
    u = xs - col * bw                                  # px inside the brick, across
    v = yy - row * ch                                  # px inside the course, down
    rng = np.random.default_rng(seed)
    nb = courses * across
    base = rng.uniform(0.80, 1.18, nb)
    hue = rng.uniform(-1, 1, nb)
    soot = (rng.random(nb) < 0.10) * rng.uniform(0.15, 0.32, nb)
    pale = (rng.random(nb) < 0.08) * rng.uniform(0.15, 0.35, nb)
    idx = row * across + col
    k = base[idx]
    # clay colour: a deep red-brown, a little orange or purple per brick
    r = 0.29 * k + 0.035 * hue[idx]
    g = 0.135 * k + 0.012 * hue[idx]
    b = 0.10 * k - 0.010 * hue[idx]
    sand = 0.10 * pnoise(h, w, h / 2.0, w / 2.0, seed + 1) + 0.05 * pnoise(h, w, h / 9.0, w / 9.0, seed + 2)
    blot = 0.10 * pnoise(h, w, courses * 1.2, across * 3.0, seed + 3)
    f = 1 + sand + blot
    f = f * (1 - soot[idx]) + pale[idx] * 0.6
    r, g, b = r * f, g * f, b * f
    # arrises: the edges of every brick catch a little light at the top, fall into shadow at the bottom
    e_top = np.clip(1 - (v - joint / 2) / 6.0, 0, 1)
    e_bot = np.clip(1 - (ch - joint / 2 - v) / 9.0, 0, 1)
    lit = 1 + 0.22 * e_top - 0.30 * e_bot
    r, g, b = r * lit, g * lit, b * lit
    # the joints (raked): grey-brown mortar, a dark shadow line under each brick
    in_h = (v < joint / 2) | (v > ch - joint / 2)
    in_v = (u < joint / 2) | (u > bw - joint / 2)
    mort = in_h | in_v
    mv = 0.16 + 0.03 * pnoise(h, w, h / 3.0, w / 3.0, seed + 4)
    shadow = np.where(v < joint / 2, 0.55 + 0.45 * (v / (joint / 2)), 1.0)
    r = np.where(mort, mv * 1.05 * shadow, r)
    g = np.where(mort, mv * 1.00 * shadow, g)
    b = np.where(mort, mv * 0.92 * shadow, b)
    rgb = np.stack([r, g, b], -1)
    return _save((np.clip(rgb, 0, 1) * 255).astype(np.uint8), "wall.png")


# ------------------------------------------------------------------ plywood
def make_plywood(n=512, seed=21):
    grain = 0.06 * pnoise(n, n, 60, 1.2, seed) + 0.035 * pnoise(n, n, 200, 3, seed + 1)
    wave = 0.04 * np.sin(np.linspace(0, 6 * math.pi, n))[None, :] * pnoise(n, n, 2, 2, seed + 2)
    streak = np.clip(pnoise(n, n, 90, 0.8, seed + 3) - 1.6, 0, None) * 0.08
    v = 0.80 + grain + wave - streak + 0.02 * pnoise(n, n, 6, 6, seed + 4)
    rgb = np.stack([v * 0.98, v * 0.86, v * 0.66], -1)
    return _save((np.clip(rgb, 0, 1) * 255).astype(np.uint8), "plywood.png")


# ------------------------------------------------------------------ concrete
def make_concrete(n=512, seed=41):
    rng = np.random.default_rng(seed)
    v = 0.56 + 0.05 * pnoise(n, n, 3, 3, seed) + 0.03 * pnoise(n, n, 20, 20, seed + 1)
    v += 0.025 * pnoise(n, n, 1.0, 40, seed + 2)                  # the form boards' grain (horizontal)
    pores = rng.random((n, n)) < 0.0035
    yy, xx = np.mgrid[0:n, 0:n]
    for py, px in zip(*np.nonzero(pores)):
        rr = rng.uniform(1.0, 2.6)
        dy = (yy[max(0, py - 3):py + 4, max(0, px - 3):px + 4] - py)
        dx = (xx[max(0, py - 3):py + 4, max(0, px - 3):px + 4] - px)
        v[max(0, py - 3):py + 4, max(0, px - 3):px + 4] -= 0.25 * np.clip(1 - np.sqrt(dx * dx + dy * dy) / rr, 0, 1)
    rgb = np.stack([v * 0.99, v * 0.99, v * 1.0], -1)
    return _save((np.clip(rgb, 0, 1) * 255).astype(np.uint8), "concrete.png")


# ------------------------------------------------------------------ hero brick sprites
def _brick(w, h, seed, name):
    rng = np.random.default_rng(seed)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    v = 0.86 + 0.06 * pnoise(h, w, h / 3.0, w / 3.0, seed) + 0.04 * pnoise(h, w, h / 1.5, w / 1.5, seed + 1)
    # sand specks
    sp = rng.random((h, w))
    v -= 0.10 * (sp < 0.025) - 0.05 * (sp > 0.985)
    # bevelled edges: lit top, shaded bottom and right
    t = np.clip(1 - yy / (h * 0.10), 0, 1)
    bt = np.clip(1 - (h - 1 - yy) / (h * 0.16), 0, 1)
    rt = np.clip(1 - (w - 1 - xx) / (w * 0.035), 0, 1)
    lt = np.clip(1 - xx / (w * 0.03), 0, 1)
    v = v * (1 + 0.16 * t - 0.32 * bt - 0.18 * rt + 0.06 * lt)
    a = np.ones((h, w), np.float32)
    # chipped arrises: a few nibbles out of the corners and edges
    for _ in range(6):
        side = rng.integers(4)
        if side < 2:
            cx, cy = rng.uniform(0, w), (0.0 if side == 0 else h - 1.0)
        else:
            cx, cy = (0.0 if side == 2 else w - 1.0), rng.uniform(0, h)
        r = rng.uniform(0.04, 0.09) * h
        a = np.where((xx - cx) ** 2 + (yy - cy) ** 2 < r * r, 0.0, a)
    # soft anti-aliased outer edge
    edge = np.minimum.reduce([xx + 0.5, w - 0.5 - xx, yy + 0.5, h - 0.5 - yy])
    a = a * np.clip(edge / 1.5, 0, 1)
    rgba = np.stack([v, v * 0.985, v * 0.96, a], -1)
    return _save((np.clip(rgba, 0, 1) * 255).astype(np.uint8), name, "RGBA")


def make_brick():
    return _brick(320, 94, 51, "brick.png")


def make_header():
    return _brick(200, 128, 61, "header.png")


def make(force=False, only=()):
    jobs = {"wall.png": make_wall, "plywood.png": make_plywood, "concrete.png": make_concrete,
            "brick.png": make_brick, "header.png": make_header}
    for name, fn in jobs.items():
        if only and name.split(".")[0] not in only:
            continue
        if force or not (PREP / name).exists():
            fn()


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    make(force="--force" in sys.argv, only=tuple(args))
    print("assets/prep:", sorted(p.name for p in PREP.glob("*.png")))
