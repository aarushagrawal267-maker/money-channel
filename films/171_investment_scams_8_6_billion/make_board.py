"""The textures of this film: THE WHARF AT NIGHT (a lobster wharf after the boats are in, seen from above: wet
weathered dock planks laid across the frame with black water in the gaps, iron nail pairs over the joists, butt
joints, knots and wet patches). scene.py draws the traps, the mesh, the rope, the buoys, the phone and every word;
this file makes the surfaces (tiled with drawImageRect, never an image shader) and the soft shadows.

Writes (once; --force redoes it) into assets/prep/:
  planks.png    the deck (RGB, seamless both ways, 2048 px = PLANK_TILE world px, PLANKS_PER_TILE planks).
  shadow.png    a soft round contact shadow (RGBA, 128 px).
  rshadow.png   a soft rounded-rect shadow (RGBA, 256 x 128).

    python3 films/171_investment_scams_8_6_billion/make_board.py [--force] [name ...]
"""
import pathlib
import sys

import numpy as np
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

PLANK_TILE = 4096.0                 # world px covered by one planks.png (2048 px)
PLANKS_PER_TILE = 10
PITCH = PLANK_TILE / PLANKS_PER_TILE    # 409.6 world px from one plank to the next
GAP = 22.0                          # world px of black water between two planks (centred on k * PITCH)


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


def planks(n=2048):
    rng = np.random.default_rng(171)
    k = n / PLANK_TILE                                 # texture px per world px
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    pitch = n / PLANKS_PER_TILE
    row = np.floor(yy / pitch).astype(int)
    v = (yy - row * pitch) / pitch                     # 0..1 across a plank (0 = the gap above it)
    # grain: long streaks along x, fine across y
    g1 = pnoise(n, n, 260.0, 5.0, 1)
    g2 = pnoise(n, n, 900.0, 14.0, 2)
    cloud = pnoise(n, n, 6.0, 6.0, 3)
    wet = pnoise(n, n, 3.0, 4.0, 4)
    img = np.zeros((n, n, 3), np.float32)
    for r in range(PLANKS_PER_TILE):
        m = row == r
        tone = rng.uniform(0.86, 1.12)
        warm = rng.uniform(-6, 8)
        base = np.array([86 + warm, 82 + warm * 0.4, 76 - warm * 0.3], np.float32) * tone
        img[m] = base
        # a butt joint somewhere along this plank (x wraps, so it stays seamless)
        jx = rng.uniform(0.05, 0.95) * n
        dj = np.abs(((xx[m] - jx + n / 2) % n) - n / 2)
        img[m] *= (0.35 + 0.65 * np.clip(dj / (5 * k * 2), 0, 1))[:, None]
        # nail pairs over the joists (every quarter tile), plus two at the joint
        for jx_ in [n * (q + 0.5) / 4 for q in range(4)] + [jx - 9 * k * 2, jx + 9 * k * 2]:
            for vy in (0.26, 0.74):
                cy = (r + vy) * pitch
                d = np.hypot(((xx - jx_ + n / 2) % n) - n / 2, yy - cy)
                ring = np.exp(-(d / (9 * k * 2)) ** 2)
                img[..., 0] -= 30 * ring * m
                img[..., 1] -= 34 * ring * m
                img[..., 2] -= 36 * ring * m
                rust = np.exp(-(d / (22 * k * 2)) ** 2) * (1 - ring)
                img[..., 0] += 10 * rust * m
                img[..., 2] -= 6 * rust * m
        # one or two knots
        for _ in range(rng.integers(0, 3)):
            kx, ky = rng.uniform(0, n), (r + rng.uniform(0.3, 0.7)) * pitch
            dx = ((xx - kx + n / 2) % n) - n / 2
            d = np.hypot(dx / 2.6, yy - ky) / (rng.uniform(10, 18) * k * 2)
            img *= (1 - 0.32 * np.exp(-d ** 2) * m)[..., None]
            img *= (1 - 0.10 * np.exp(-((d - 1.6) / 0.35) ** 2) * m)[..., None]
    grain = 1.0 + 0.085 * g1 + 0.05 * g2 + 0.05 * cloud
    img *= grain[..., None]
    # wet patches: darker and a little bluer
    wmask = np.clip((wet - 0.3) * 0.8, 0, 1)
    img *= (1 - 0.22 * wmask)[..., None]
    img[..., 2] += 6 * wmask
    # plank edges: rounded (dark at the edges, a faint highlight on the upper edge), then the gap
    edge = np.minimum(v, 1 - v) * pitch / k           # world px from the nearest gap centre line
    half = GAP / 2
    shade = np.clip((edge - half) / 26.0, 0, 1) ** 0.6
    img *= (0.55 + 0.45 * shade)[..., None]
    hl = np.exp(-((edge - half - 10) / 7.0) ** 2) * (v > 0.5)
    img += 10 * hl[..., None]
    gap = edge < half
    water = np.array([7, 11, 16], np.float32)
    img[gap] = water * (1 + 0.4 * cloud[gap, None])
    return _save(np.clip(img, 0, 255).astype(np.uint8), "planks.png", "RGB")


def shadow(n=128):
    yy, xx = (np.mgrid[0:n, 0:n].astype(np.float32) + 0.5) / n - 0.5
    r = np.hypot(xx, yy) / 0.5
    a = np.clip(1 - r, 0, 1) ** 1.6 * 235
    arr = np.dstack([np.zeros((n, n, 3), np.float32), a]).astype(np.uint8)
    return _save(arr, "shadow.png", "RGBA")


def rshadow(w=256, h=128):
    yy, xx = (np.mgrid[0:h, 0:w].astype(np.float32) + 0.5)
    dx = np.maximum(np.abs(xx - w / 2) - (w / 2 - 0.22 * h), 0)
    dy = np.maximum(np.abs(yy - h / 2) - (h / 2 - 0.22 * h), 0)
    d = np.hypot(dx, dy) / (0.22 * h)
    a = np.clip(1 - d, 0, 1) ** 1.8 * 220
    arr = np.dstack([np.zeros((h, w, 3), np.float32), a]).astype(np.uint8)
    return _save(arr, "rshadow.png", "RGBA")


MAKERS = dict(planks=planks, shadow=shadow, rshadow=rshadow)


def make(force=False, names=None):
    for k, fn in MAKERS.items():
        if names and k not in names:
            continue
        if force or not (PREP / f"{k}.png").exists():
            fn()


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    make(force="--force" in sys.argv, names=args or None)
    print("made:", len(list(PREP.glob("*.png"))), "files")
