"""The board of this film: THE OLD SCOREBOARD. The face of a hand-operated cricket scoreboard, seen straight on at
dusk: horizontal tongue-and-groove timber boards painted deep scoreboard green, the paint worn thin and chipped at
the edges and joints so grey timber shows through, brush marks running along each board, rows of nail heads at the
studs (a few with a rust bleed), rain streaks. scene.py hangs the number plates on it, slides the name boards along
their rails and opens the operator's windows.

Writes (once; --force redoes it) into assets/prep/:
  board.png   seamless tile, 2048 x 2048 px drawn at 4096 x 4096 world px (16 boards of 256 world px)
  plate.png   scratched enamel / chipped paint wear for plates and name boards (luminance in RGB, alpha = wear)
  wood.png    weathered bare timber for window frames and rails (seamless, 1024 px)

    python3 films/121_ipl_money/make_board.py [--force]
"""
import pathlib
import sys

import numpy as np
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

TILE = 4096.0                 # world px of one board tile
PLANK = 256.0                 # world px per timber board
STUD = 1024.0                 # world px between stud lines (nail rows)
K = 0.5                       # image px per world px in board.png
GREEN = np.array([22, 50, 37], np.float32)        # the paint
TIMBER = np.array([74, 72, 63], np.float32)       # grey weathered wood under it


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
    return np.real(np.fft.ifft2(np.fft.fft2(a) * g)).astype(np.float32)


def _save(img, name, mode="RGB"):
    PREP.mkdir(parents=True, exist_ok=True)
    out = PREP / name
    tmp = out.with_suffix(".tmp.png")
    Image.fromarray(img, mode).save(tmp)
    tmp.replace(out)                                   # atomic: render workers may call make() at once
    return out


def make_board():
    N = int(TILE * K)                                   # 2048
    ph = PLANK * K                                      # 128 px a board
    rng = np.random.default_rng(121)
    yy, xx = np.mgrid[0:N, 0:N].astype(np.float32)
    plank = (yy // ph).astype(np.int32)
    v = (yy - plank * ph) / ph                          # 0 at the top of a board, 1 at its bottom
    npl = int(N / ph)

    # wood grain under the paint: long wavy lines along each board
    warp = pnoise(N, N, 3, 1.5, 3) * 10 + pnoise(N, N, 12, 4, 4) * 2.5
    grain = np.sin((yy + warp + plank * 37.0) * 0.55) * 0.5 + 0.5
    grain = grain ** 3
    # brush marks: streaks running along the boards
    brush = pnoise(N, N, 220, 3, 5) * 0.6 + pnoise(N, N, 60, 1.2, 6) * 0.4
    # big soft mottling of the paint (sun, repainting)
    mott = pnoise(N, N, 2.5, 2.5, 7) * 0.6 + pnoise(N, N, 7, 7, 8) * 0.4

    img = np.zeros((N, N, 3), np.float32)
    per = rng.uniform(0.9, 1.1, npl)
    hue = rng.uniform(-3, 3, npl)
    k = per[plank][..., None]
    img += GREEN * k
    img[..., 0] += hue[plank]
    img *= (1 + 0.10 * mott[..., None] + 0.07 * brush[..., None] + 0.11 * (grain[..., None] - 0.25))

    # wear: paint thin and chipped where the noise is high, more near the board edges
    edge = np.clip(1 - np.minimum(v, 1 - v) / 0.12, 0, 1) ** 2
    wearf = pnoise(N, N, 40, 14, 9) * 0.55 + pnoise(N, N, 140, 50, 10) * 0.45 + 1.1 * edge + 0.35 * mott
    thin = np.clip((wearf - 1.0) / 0.6, 0, 1)                       # paint worn thin: lighter, greyer
    img = img * (1 - 0.35 * thin[..., None]) + (GREEN * 1.25 + 18) * (0.35 * thin[..., None])
    chip = np.clip((wearf - 1.85) / 0.15, 0, 1)                        # chipped through to bare timber
    wood = TIMBER * (0.8 + 0.25 * grain[..., None]) * (1 + 0.1 * pnoise(N, N, 80, 20, 11)[..., None])
    img = img * (1 - chip[..., None]) + wood * chip[..., None]
    # chip edges catch the light a little (the paint layer's lip)
    lip = np.clip(blur(chip, 0.8) - chip, 0, 1)
    img += lip[..., None] * np.array([10, 13, 10], np.float32)

    # board joints: a dark groove at the bottom of each board, a lit lip at the top of the next
    g = np.exp(-((v - 1.0) * ph / 1.6) ** 2) + np.exp(-((v - 0.0) * ph / 1.2) ** 2) * 0.0
    img *= (1 - 0.75 * np.exp(-((1 - v) * ph / 1.8) ** 2))[..., None]
    img += (np.exp(-((v - 0.025) * ph / 1.4) ** 2) * 16)[..., None] * np.array([1.0, 1.1, 1.0])
    img *= (1 - 0.10 * np.clip((v - 0.75) / 0.25, 0, 1))[..., None]                 # each board shades a touch lower down

    # nail heads at the studs: two per board, a few with a rust bleed
    sx = int(STUD * K)
    for p in range(npl):
        for s in range(0, N, sx):
            for vv in (0.28, 0.72):
                cx = (s + rng.uniform(-4, 4) + sx * 0.5) % N
                cy = p * ph + vv * ph + rng.uniform(-3, 3)
                r = rng.uniform(3.2, 4.2)
                x0, x1 = int(cx - 30), int(cx + 30)
                y0, y1 = int(cy - 10), int(cy + 60)
                ys = np.arange(y0, y1) % N
                xs = np.arange(x0, x1) % N
                X, Y = np.meshgrid(np.arange(x0, x1), np.arange(y0, y1))
                d = np.hypot(X - cx, Y - cy)
                patch = img[np.ix_(ys, xs)]
                head = np.clip(r - d, 0, 1)[..., None]
                shade = np.clip(0.5 + 0.5 * ((cx - X) + (cy - Y)) / max(r, 1), 0, 1)[..., None]
                col = np.array([40, 42, 40]) + shade * np.array([50, 48, 44])
                patch = patch * (1 - head) + col * head
                if rng.random() < 0.3:                                 # rust bleed below the nail
                    run = np.clip(1 - np.abs(X - cx) / 2.6, 0, 1) * np.clip((Y - cy) / 4, 0, 1) * np.exp(-(Y - cy) / rng.uniform(14, 40))
                    patch = patch * (1 - 0.6 * run[..., None]) + np.array([96, 52, 26]) * 0.6 * run[..., None]
                img[np.ix_(ys, xs)] = patch

    # rain streaks: faint darker vertical runs
    streak = blur(np.clip(pnoise(N, N, 1.2, 160, 12), 0, None), 1.0)
    img *= (1 - 0.035 * streak)[..., None]
    img += pnoise(N, N, 500, 500, 13)[..., None] * 1.8                 # fine grain
    return _save(img.clip(0, 255).astype(np.uint8), "board.png")


def make_plate(n=512):
    """Scratches, chips and rust freckles for plates and name boards: alpha = how much wear shows."""
    rng = np.random.default_rng(5)
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    a = np.zeros((n, n), np.float32)
    for _ in range(70):                                               # scratches: short straight lines
        x0, y0 = rng.uniform(0, n, 2)
        ang = rng.uniform(-0.5, 0.5) + (np.pi / 2 if rng.random() < 0.3 else 0)
        L = rng.uniform(20, 140)
        dx, dy = np.cos(ang), np.sin(ang)
        t = (xx - x0) * dx + (yy - y0) * dy
        d = np.abs(-(xx - x0) * dy + (yy - y0) * dx)
        a += np.clip(1 - d / 0.9, 0, 1) * ((t > 0) & (t < L)) * rng.uniform(0.25, 0.7)
    chips = np.clip((pnoise(n, n, 60, 60, 21) - 2.0) / 0.4, 0, 1)
    a += chips
    a += np.clip(pnoise(n, n, 120, 120, 22) - 1.6, 0, 1) * 0.5
    out = np.zeros((n, n, 4), np.uint8)
    out[..., :3] = 200
    out[..., 3] = (np.clip(a, 0, 1) * 255).astype(np.uint8)
    return _save(out, "plate.png", "RGBA")


def make_wood(n=1024):
    """Weathered bare timber (silver-grey), grain running across the tile, for window frames and rails."""
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    warp = pnoise(n, n, 4, 1.5, 31) * 14
    grain = (np.sin((yy + warp) * 0.42) * 0.5 + 0.5) ** 2
    fine = pnoise(n, n, 300, 6, 32)
    base = np.array([104, 96, 84], np.float32)
    img = base * (0.82 + 0.22 * grain[..., None] + 0.05 * fine[..., None] + 0.06 * pnoise(n, n, 3, 3, 33)[..., None])
    cracks = np.clip((pnoise(n, n, 200, 3, 34) - 2.2) / 0.3, 0, 1)
    img *= (1 - 0.5 * cracks)[..., None]
    return _save(img.clip(0, 255).astype(np.uint8), "wood.png")


def make(force=False):
    jobs = {"board.png": make_board, "plate.png": make_plate, "wood.png": make_wood}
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
