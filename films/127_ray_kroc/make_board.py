"""The textures of this film: THE SODA FOUNTAIN AFTER CLOSING. A 1950s soda-fountain back bar at night: smoked
mirror panels in chrome frames, engine-turned stainless pilasters, glass shelves, black felt letter boards.
scene.py draws the frames, shelves, mixers, glasses, boards, prints and every word; this file makes the seamless
textures they sit on (tiled with drawImageRect, never an image shader).

Writes (once; --force redoes it) into assets/prep/:
  mirror.png   smoked antique mirror: very dark warm glass, silvering that has clouded and foxed a little, faint
               vertical wipe marks. 1024 px = 2048 world px, seamless.
  steel.png    engine-turned ("jewelled") stainless: overlapping discs of circular brushing in a staggered grid, the
               classic 1950s diner finish. 512 px = 1024 world px, seamless.
  felt.png     black felt of a changeable-letter board: fine fibres and the horizontal grooves the letters push
               into. 512 px = 1024 world px (one groove every 64 world px), seamless.
  check.png    pale green guest-check paper with a soft fibre. 512 px = 1024 world px, seamless.

    python3 films/127_ray_kroc/make_board.py [--force] [name ...]
"""
import pathlib
import sys

import numpy as np
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

MIRROR_W = 2048.0        # world px of one mirror tile
STEEL_W = 1024.0
FELT_W = 1024.0
FELT_PITCH = 64.0        # world px between felt grooves
CHECK_W = 1024.0


def pnoise(h, w, sy, sx, seed):
    """Periodic (tileable) noise, unit std: sy / sx = cut-off in cycles across the tile (anisotropic)."""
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


def make_mirror(n=1024):
    cloud = pnoise(n, n, 3.0, 3.0, 21) * 0.6 + pnoise(n, n, 9.0, 9.0, 22) * 0.3      # clouded silvering
    wipe = pnoise(n, n, 1.2, 40.0, 23) * 0.25                                        # faint vertical wipes
    fine = pnoise(n, n, 120.0, 120.0, 24) * 0.12
    v = cloud + wipe + fine
    # foxing: a few soft dark freckles where the silver has gone
    rng = np.random.default_rng(25)
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    fox = np.zeros((n, n), np.float32)
    for _ in range(90):
        cx, cy = rng.uniform(0, n, 2)
        r = rng.uniform(2.5, 14.0)
        dx = np.minimum(np.abs(xx - cx), n - np.abs(xx - cx))
        dy = np.minimum(np.abs(yy - cy), n - np.abs(yy - cy))
        fox += rng.uniform(0.4, 1.0) * np.exp(-(dx ** 2 + dy ** 2) / (2 * r * r))
    v = v - 0.9 * np.clip(fox, 0, 1.4)
    base = np.array([23.0, 20.0, 22.0])
    tint = np.array([1.0, 0.92, 0.86])                                               # warm grey silvering
    img = base[None, None, :] + (v[..., None] * 5.0) * tint[None, None, :]
    return _save(np.clip(img, 0, 255).astype(np.uint8), "mirror.png")


def make_steel(n=512, pitch=64, r=50):
    """Engine-turned discs: each disc a patch of circular brushing whose sheen depends on the angle round it."""
    rng = np.random.default_rng(31)
    img = np.full((n, n), 0.5, np.float32)
    yy, xx = np.mgrid[-r:r + 1, -r:r + 1].astype(np.float32)
    rr = np.sqrt(xx ** 2 + yy ** 2)
    th = np.arctan2(yy, xx)
    inside = rr <= r
    rows = n // pitch
    for j in range(rows * 2):
        for i in range(n // pitch):
            cx = i * pitch + (pitch // 2 if j % 2 else 0)
            cy = j * pitch // 2
            phi = rng.uniform(-0.25, 0.25) + 0.6
            sheen = 0.5 + 0.30 * np.cos(2 * (th - phi)) + 0.05 * np.sin(rr * 1.9 + rng.uniform(0, 6))
            sheen += 0.06 * (1 - rr / r)                      # a little brighter at the centre of the swirl
            rim = np.clip((rr - (r - 3)) / 3, 0, 1)
            patch = sheen * (1 - 0.35 * rim)
            for oy in (-n, 0, n):
                for ox in (-n, 0, n):
                    x0, y0 = cx - r + ox, cy - r + oy
                    xs0, ys0 = max(0, x0), max(0, y0)
                    xs1, ys1 = min(n, x0 + 2 * r + 1), min(n, y0 + 2 * r + 1)
                    if xs0 >= xs1 or ys0 >= ys1:
                        continue
                    sub = patch[ys0 - y0:ys1 - y0, xs0 - x0:xs1 - x0]
                    msk = inside[ys0 - y0:ys1 - y0, xs0 - x0:xs1 - x0]
                    reg = img[ys0:ys1, xs0:xs1]
                    reg[msk] = sub[msk]
    img += pnoise(n, n, 200.0, 200.0, 32) * 0.03
    g = np.clip(img, 0, 1)
    rgb = np.stack([70 + 150 * g, 72 + 152 * g, 78 + 156 * g], -1)
    return _save(np.clip(rgb, 0, 255).astype(np.uint8), "steel.png")


def make_felt(n=512):
    pitch = int(round(FELT_PITCH * n / FELT_W))            # 32 px
    fib = pnoise(n, n, 160.0, 160.0, 41) * 0.5 + pnoise(n, n, 40.0, 40.0, 42) * 0.35
    y = np.arange(n, dtype=np.float32)[:, None] % pitch
    groove = np.where(y < 6, -1.0, 0.0) + np.where((y >= 6) & (y < 9), 0.55, 0.0)    # dark slot, a lit lip under it
    v = fib * 0.5 + groove * 1.0
    base = np.array([21.0, 20.0, 22.0])
    img = base[None, None, :] + v[..., None] * 7.0
    return _save(np.clip(img, 0, 255).astype(np.uint8), "felt.png")


def make_check(n=512):
    f = pnoise(n, n, 60.0, 60.0, 51) * 0.6 + pnoise(n, n, 8.0, 8.0, 52) * 0.4
    base = np.array([226.0, 236.0, 214.0])
    img = base[None, None, :] + f[..., None] * np.array([3.5, 3.0, 3.5])[None, None, :]
    return _save(np.clip(img, 0, 255).astype(np.uint8), "check.png")


MAKERS = {"mirror": make_mirror, "steel": make_steel, "felt": make_felt, "check": make_check}


def make(force=False, names=None):
    for name, fn in MAKERS.items():
        if names and name not in names:
            continue
        if force or not (PREP / f"{name}.png").exists():
            fn()


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    make(force="--force" in sys.argv, names=args or None)
    print("textures in", PREP)
