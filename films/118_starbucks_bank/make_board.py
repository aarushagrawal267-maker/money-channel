"""The board of this film: THE CLOAKROOM WALL. The back wall of an old theatre's cloakroom, behind the attendant,
seen face on under one warm lamp: tongue-and-groove beadboard painted in OXBLOOD lacquer (vertical boards, each with
a V-groove and a rounded bead beside it, brushed lacquer streaks along the boards, a little wood grain telegraphing
through the paint, the odd end joint, scuffs and paint chips where coats have rubbed for decades).

Writes (once; --force redoes it) into assets/prep/:
  wall.png    seamless 2048 px tile of the wall (scene.py draws it TILE = 5120 world px wide: one board = 320 world px)
  fibre.png   paper fibre for the claim tickets (RGBA 512, seamless; light and dark flecks, alpha = strength)
  ink.png     letterpress ink texture (RGBA 512, seamless; alpha = where the ink is thin)
  brush.png   signwriter's paint (RGBA 512, seamless; horizontal brush streaks, alpha = where the paint is thin)
  wood.png    varnished beech for the clip hangers (RGB 1024 x 256, seamless in x: long grain)

    python3 films/118_starbucks_bank/make_board.py [--force]
"""
import pathlib
import sys

import numpy as np
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"
N = 2048                      # wall tile, image px
TILE = 5120.0                 # world px one tile spans
BOARD_W = 128                 # image px per board (16 boards a tile): 320 world px


def pnoise(h, w, sy, sx, seed):
    """Periodic (tileable) noise, unit std: sy / sx = cut-off in cycles across the tile (anisotropic)."""
    rng = np.random.default_rng(seed)
    n = rng.standard_normal((h, w))
    fy = np.fft.fftfreq(h)[:, None] * h / sy
    fx = np.fft.fftfreq(w)[None, :] * w / sx
    out = np.real(np.fft.ifft2(np.fft.fft2(n) * np.exp(-(fx ** 2 + fy ** 2))))
    return ((out - out.mean()) / (out.std() + 1e-9)).astype(np.float32)


def blur(a, r):
    h, w = a.shape
    fy, fx = np.fft.fftfreq(h)[:, None], np.fft.fftfreq(w)[None, :]
    g = np.exp(-2 * (np.pi * r) ** 2 * (fx ** 2 + fy ** 2))
    return np.real(np.fft.ifft2(np.fft.fft2(a) * g)).astype(np.float32)


def smooth(e0, e1, x):
    t = np.clip((x - e0) / (e1 - e0), 0, 1)
    return t * t * (3 - 2 * t)


def _save(img, name, mode="RGB"):
    PREP.mkdir(parents=True, exist_ok=True)
    out = PREP / name
    tmp = out.with_suffix(".tmp.png")
    Image.fromarray(img, mode).save(tmp)
    tmp.replace(out)                                   # atomic: render workers may call make() at once
    return out


# ------------------------------------------------------------------ the wall
def make_wall():
    n = N
    rng = np.random.default_rng(118)
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    board = (xx // BOARD_W).astype(np.int32)
    u = (xx % BOARD_W) / BOARD_W                       # 0..1 across a board
    base = np.array([94, 27, 31], np.float32)          # oxblood lacquer
    # each board a slightly different tone (lacquer laid on board by board), and a few end joints, staggered
    tone = np.zeros((n, n), np.float32)
    joint = np.full((n, n), 1e9, np.float32)
    for b in range(n // BOARD_W):
        m = board == b
        tone[m] = rng.uniform(-0.035, 0.035)
        if rng.random() < 0.55:                        # an end joint somewhere up this board
            yj = rng.uniform(0, n)
            d = np.abs(yy[m] - yj)
            d = np.minimum(d, n - d)
            joint[m] = np.minimum(joint[m], d)
            seg = m & (((yy - yj) % n) < n / 2)
            tone[seg] += rng.uniform(-0.03, 0.03)
    # brushed lacquer streaks along the boards, a little wood grain telegraphing through, broad mottle
    streak = 0.020 * pnoise(n, n, 6, 260, 1) + 0.012 * pnoise(n, n, 20, 700, 2)
    grain_w = np.sin(xx * 0.55 + 7 * pnoise(n, n, 3, 18, 3) + board * 1.7)
    grain = 0.018 * np.clip(grain_w, 0, 1) ** 6
    mott = 0.035 * pnoise(n, n, 3, 3, 4) + 0.015 * pnoise(n, n, 12, 12, 5)
    lum = 1 + tone + streak - grain + mott
    # sheen: each board is a touch convex under a lamp up and to the left
    lum *= 1 + 0.035 * np.cos((u - 0.38) * np.pi)
    img = base[None, None, :] * lum[..., None]
    # the V-groove at the board edge (dark, with a lit far wall) and the bead beside it
    gx = u * BOARD_W                                   # image px from the left edge of the board
    groove = np.exp(-((gx - 0.0) / 1.6) ** 2) + np.exp(-((gx - BOARD_W) / 1.6) ** 2)
    lit = np.exp(-((gx - 2.6) / 1.1) ** 2)
    bead_c = 11.0
    bead = np.clip(1 - ((gx - bead_c) / 4.2) ** 2, 0, 1)
    bead_hi = np.exp(-((gx - (bead_c - 1.8)) / 1.2) ** 2)
    bead_sh = np.exp(-((gx - (bead_c + 3.8)) / 1.3) ** 2) + np.exp(-((gx - (bead_c - 5.2)) / 1.0) ** 2)
    img *= (1 - 0.62 * groove - 0.22 * bead_sh + 0.10 * bead + 0.30 * bead_hi + 0.10 * lit)[..., None]
    # end joints: a fine dark line with a lit lip
    img *= (1 - 0.45 * np.exp(-(joint / 1.0) ** 2) + 0.10 * np.exp(-((joint - 2.2) / 0.9) ** 2))[..., None]
    # scuffs (paler, where coats rub) and chips (the pale primer shows through)
    scuff = np.clip(pnoise(n, n, 8, 30, 6) - 1.9, 0, None) * np.clip(pnoise(n, n, 60, 60, 7), 0, None)
    img += np.array([40, 22, 20], np.float32) * np.clip(scuff * 0.22, 0, 0.35)[..., None]
    chips = np.zeros((n, n), np.float32)
    for _ in range(26):
        cx_, cy_ = rng.uniform(0, n, 2)
        r = rng.uniform(1.2, 3.5)
        d = np.sqrt(np.minimum(np.abs(xx - cx_), n - np.abs(xx - cx_)) ** 2 + np.minimum(np.abs(yy - cy_), n - np.abs(yy - cy_)) ** 2)
        loc = d < 8
        chips[loc] = np.maximum(chips[loc], 1 - smooth(0.6, 1.0, d[loc] / r))
    img = img * (1 - 0.8 * chips[..., None]) + np.array([150, 120, 100], np.float32) * (0.8 * chips[..., None])
    # dust caught on the beads
    dust = (rng.random((n, n)) > 0.9993).astype(np.float32)
    img += 18 * blur(dust, 0.6)[..., None] * 3
    return _save(img.clip(0, 255).astype(np.uint8), "wall.png")


# ------------------------------------------------------------------ small textures
def make_fibre(n=512):
    """Paper: soft cloud, short fibres in both tones; rgb white/black, alpha = strength."""
    cloud = 0.6 * pnoise(n, n, 18, 18, 11)
    fib = pnoise(n, n, 200, 40, 12) * 0.5 + pnoise(n, n, 40, 200, 13) * 0.5
    v = cloud + 0.7 * fib
    v = (v - v.mean()) / (v.std() + 1e-9)
    rgb = np.where(v[..., None] > 0, 255, 0).astype(np.uint8) * np.ones((1, 1, 3), np.uint8)
    alpha = np.clip(np.abs(v) * 26, 0, 70).astype(np.uint8)
    return _save(np.dstack([rgb, alpha[..., None]]), "fibre.png", "RGBA")


def make_ink(n=512):
    """Letterpress: the ink is a little thin in places (alpha = how much is knocked back), plus fine pinholes."""
    rng = np.random.default_rng(21)
    thin = np.clip(0.5 + 0.3 * pnoise(n, n, 30, 30, 22) + 0.15 * pnoise(n, n, 120, 120, 23), 0, 1)
    pin = blur((rng.random((n, n)) > 0.995).astype(np.float32), 0.7) * 5
    k = np.clip(0.35 * thin + pin, 0, 1)
    out = np.zeros((n, n, 4), np.uint8)
    out[..., 3] = (k * 255).astype(np.uint8)
    return _save(out, "ink.png", "RGBA")


def make_brush(n=512):
    """Signwriter's paint: long horizontal brush streaks (alpha = where the paint is thin)."""
    s = pnoise(n, n, 140, 3, 31) * 0.8 + pnoise(n, n, 300, 8, 32) * 0.4
    k = np.clip(0.5 + 0.35 * s, 0, 1)
    out = np.zeros((n, n, 4), np.uint8)
    out[..., 3] = (k * 255).astype(np.uint8)
    return _save(out, "brush.png", "RGBA")


def make_wood(w=1024, h=256):
    """Varnished beech for the wooden hangers: long grain along x, seamless in x."""
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    g = np.sin(yy * 0.35 + 5 * pnoise(h, w, 6, 2, 41)) * 0.5 + 0.5
    fl = pnoise(h, w, 40, 4, 42)
    lum = 1 + 0.10 * (g ** 3) - 0.06 * fl * 0.5 + 0.03 * pnoise(h, w, 4, 6, 43)
    base = np.array([176, 118, 64], np.float32)
    img = base[None, None, :] * lum[..., None]
    return _save(img.clip(0, 255).astype(np.uint8), "wood.png")


def make(force=False):
    jobs = {"wall.png": make_wall, "fibre.png": make_fibre, "ink.png": make_ink, "brush.png": make_brush,
            "wood.png": make_wood}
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
