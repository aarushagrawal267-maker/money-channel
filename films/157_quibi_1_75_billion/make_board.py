"""The textures of this film: THE DARK STAGE. scene.py draws the stage floor's joints, the light, the props and every
word; this file makes the surfaces (tiled with drawImageRect, never an image shader) and the film-can sprite.

Writes (once; --force redoes it) into assets/prep/:
  floor.png  the soundstage floor (RGB, seamless): charcoal-painted concrete, warm grey: a slow tonal drift, fine grit,
             pale dolly-wheel scuffs in long arcs, ghosts of old tape, a few paint specks. 1024 px = FLOOR_W world px.
  crepe.png  tape (L, seamless): the fine crepe ridges of spike / gaffer tape, as a multiplier (128 = 1.0).
             512 px = CREPE_W world px.
  can.png    one 35 mm film can seen from above (RGBA, 256 px): a steel lid with pressed rings, a hub, a strip of
             white camera tape across it.

    python3 films/157_quibi_1_75_billion/make_board.py [--force] [name ...]
"""
import pathlib
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

FLOOR_W = 3000.0
CREPE_W = 900.0
FLOOR = (58, 56, 54)              # charcoal floor paint, warm grey (scene.py lights it)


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
    rng = np.random.default_rng(5)
    drift = pnoise(n, n, 1.6, 1.6, 11)
    mott = pnoise(n, n, 7.0, 7.0, 12)
    grit = pnoise(n, n, 380.0, 380.0, 13)
    fine = rng.standard_normal((n, n)).astype(np.float32)
    k = 1.0 + 0.055 * drift + 0.035 * mott + 0.045 * grit + 0.025 * fine
    # dolly-wheel scuffs: long pale arcs, drawn on a 3x3 tile and folded back (so they wrap seamlessly)
    sc = Image.new("L", (3 * n, 3 * n), 0)
    d = ImageDraw.Draw(sc)
    for i in range(16):
        cx, cy = rng.uniform(0, 3 * n), rng.uniform(0, 3 * n)
        r = rng.uniform(0.6, 2.4) * n
        a0 = rng.uniform(0, 360)
        span = rng.uniform(12, 40)
        w = int(rng.integers(2, 6))
        for j in range(2):                                         # a pair of wheels
            rr = r + j * rng.uniform(40, 70)
            d.arc([cx - rr, cy - rr, cx + rr, cy + rr], a0, a0 + span, fill=int(rng.integers(60, 130)), width=w)
    sc = sc.filter(ImageFilter.GaussianBlur(1.6))
    s = np.asarray(sc, np.float32) / 255.0
    scuff = sum(s[i * n:(i + 1) * n, j * n:(j + 1) * n] for i in range(3) for j in range(3))
    k += 0.22 * np.clip(scuff, 0, 1)
    # ghosts of old tape: faint pale rectangles with soft edges (also wrapped)
    gh = Image.new("L", (n, n), 0)
    g = ImageDraw.Draw(gh)
    for i in range(9):
        x, y = rng.uniform(0, n), rng.uniform(0, n)
        L_, W_ = rng.uniform(40, 150), rng.uniform(10, 16)
        if rng.random() < 0.5:
            L_, W_ = W_, L_
        for ox in (-n, 0, n):
            for oy in (-n, 0, n):
                g.rectangle([x + ox, y + oy, x + ox + L_, y + oy + W_], fill=int(rng.integers(40, 90)))
    gh = gh.filter(ImageFilter.GaussianBlur(1.2))
    k += 0.10 * np.asarray(gh, np.float32) / 255.0
    base = np.array(FLOOR, np.float32)
    img = base[None, None, :] * k[..., None]
    # paint specks: a few tiny drops of white and spike colours
    for i in range(70):
        x, y = int(rng.integers(0, n)), int(rng.integers(0, n))
        rgb = [(220, 216, 206), (220, 216, 206), (210, 70, 120), (230, 200, 60), (70, 150, 220)][int(rng.integers(0, 5))]
        r = int(rng.integers(1, 3))
        img[max(0, y - r):y + r, max(0, x - r):x + r] = np.array(rgb, np.float32) * 0.55 + img[max(0, y - r):y + r, max(0, x - r):x + r] * 0.45
    return _save(np.clip(img, 0, 255).astype(np.uint8), "floor.png", "RGB")


def crepe(n=512):
    ridge = pnoise(n, n, 6.0, 140.0, 21)                         # fine ridges across the tape's length
    fib = pnoise(n, n, 90.0, 90.0, 22)
    k = 1.0 + 0.05 * ridge + 0.03 * fib
    img = np.clip(k * 128.0, 0, 255).astype(np.uint8)
    return _save(img, "crepe.png", "L")


def can(n=256):
    """A film can lid from above: steel, pressed rings, a hub, a strip of camera tape."""
    ss = 4
    N = n * ss
    yy, xx = np.mgrid[0:N, 0:N].astype(np.float32)
    c = (N - 1) / 2
    r = np.hypot(xx - c, yy - c) / (N / 2)                       # 0 centre .. 1 rim
    ang = np.arctan2(yy - c, xx - c)
    steel = 150 + 40 * np.cos(ang - 2.3) * np.clip(r, 0, 1)      # brushed light from the upper left
    rings = 1.0 - 0.10 * (np.abs(np.sin(r * 26.0)) ** 8)
    steel = steel * rings
    steel = np.where(r > 0.93, steel * 0.72 + 30 * np.cos(ang - 2.3), steel)      # the rolled rim
    steel = np.where((r > 0.18) & (r < 0.22), steel * 0.8, steel)                  # the hub ring
    rgb = np.stack([steel * 0.98, steel * 1.0, steel * 1.04], -1)
    # the tape strip across the lid
    tape = (np.abs(yy - c + 0.08 * N) < 0.085 * N) & (r < 0.9)
    rgb[tape] = np.array([232, 228, 214], np.float32) * (0.95 + 0.05 * np.sin(xx[tape] * 0.4))[:, None]
    scrib = tape & (np.abs(np.sin(xx * 0.09) * 0.03 * N - (yy - c + 0.08 * N)) < 0.012 * N) & (np.abs(xx - c) < 0.5 * N)
    rgb[scrib] = (60, 60, 70)
    alpha = np.clip((1.0 - r) * N / 3.0, 0, 1) * 255
    img = np.dstack([np.clip(rgb, 0, 255), alpha]).astype(np.uint8)
    im = Image.fromarray(img, "RGBA").resize((n, n), Image.LANCZOS)
    PREP.mkdir(parents=True, exist_ok=True)
    tmp = PREP / "can.tmp.png"
    im.save(tmp)
    tmp.replace(PREP / "can.png")
    return PREP / "can.png"


MAKERS = {"floor.png": floor, "crepe.png": crepe, "can.png": can}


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
