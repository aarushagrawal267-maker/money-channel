"""The textures of this film: THE 2 A.M. ALERT. scene.py draws the bed (the duvet, its folds, the phone's glow and
the bedside lamp), the phone, the printouts, the fee slips, the sticky note and every word; this file makes the
surfaces (tiled with drawImageRect, never an image shader).

Writes (once; --force redoes it) into assets/prep/:
  cotton.png  the duvet cover's cloth (RGB, seamless): a cool slate-navy cotton percale: a slow tonal drift, a fine
              weave tooth (warp and weft), faint pilling. Low contrast. 1024 px = COTTON_W world px.
  folds.png   the duvet's folds (L, NOT tiled): one map stretched over the whole bed (FOLD_BOX): a height field of
              soft rolls and creases, lit from the bedside lamp at the upper left, as a multiplier (128 = 1.0).
  paper.png   printer paper (RGB, seamless): warm white with soft fibre and a faint tooth. 1024 px = PAPER_W px.

    python3 films/156_overdraft_17000_apr/make_board.py [--force] [name ...]
"""
import pathlib
import sys

import numpy as np
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

COTTON_W = 1500.0
PAPER_W = 2400.0
FOLD_BOX = (-16000.0, -28000.0, 16000.0, 20000.0)      # world box the fold map covers (x0, y0, x1, y1)
FOLD_N = (640, 960)                                    # its size in px (50 world px a texel)
COTTON = (84, 100, 138)                                 # slate-navy percale (scene.py multiplies it down to night)


def pnoise(h, w, sy, sx, seed):
    """Periodic (tileable) noise, unit std: sy / sx = cut-off in cycles across the tile."""
    rng = np.random.default_rng(seed)
    n = rng.standard_normal((h, w))
    fy = np.fft.fftfreq(h)[:, None] * h / sy
    fx = np.fft.fftfreq(w)[None, :] * w / sx
    out = np.real(np.fft.ifft2(np.fft.fft2(n) * np.exp(-(fx ** 2 + fy ** 2))))
    return ((out - out.mean()) / (out.std() + 1e-9)).astype(np.float32)


def anoise(h, w, lam, ratio, ang, seed):
    """Anisotropic noise: features about lam px long along angle ang (degrees), lam/ratio across; unit std."""
    rng = np.random.default_rng(seed)
    n = rng.standard_normal((h, w))
    fy = np.fft.fftfreq(h)[:, None]
    fx = np.fft.fftfreq(w)[None, :]
    a = np.radians(ang)
    u = fx * np.cos(a) + fy * np.sin(a)          # along
    v = -fx * np.sin(a) + fy * np.cos(a)         # across
    out = np.real(np.fft.ifft2(np.fft.fft2(n) * np.exp(-((u * lam) ** 2 + (v * lam / ratio) ** 2))))
    return ((out - out.mean()) / (out.std() + 1e-9)).astype(np.float32)


def _save(img, name, mode):
    PREP.mkdir(parents=True, exist_ok=True)
    out = PREP / name
    tmp = out.with_suffix(".tmp.png")
    Image.fromarray(img, mode).save(tmp)
    tmp.replace(out)                                   # atomic: render workers may call make() at once
    return out


def cotton(n=1024):
    drift = pnoise(n, n, 2.0, 2.0, 61)
    warp = pnoise(n, n, 420.0, 30.0, 62)                            # warp threads: fine vertical tooth
    weft = pnoise(n, n, 30.0, 420.0, 63)                            # weft: fine horizontal tooth
    pill = np.clip(pnoise(n, n, 160.0, 160.0, 64) - 2.2, 0, None)    # a little pilling
    mott = pnoise(n, n, 12.0, 12.0, 65)
    k = 1.0 + 0.035 * drift + 0.03 * warp + 0.03 * weft + 0.06 * pill + 0.02 * mott
    base = np.array(COTTON, np.float32)
    img = base[None, None, :] * k[..., None]
    return _save(np.clip(img, 0, 255).astype(np.uint8), "cotton.png", "RGB")


def folds():
    w, h = FOLD_N
    tex = 50.0                                                       # world px per texel
    pi = np.pi                                                       # anoise(lam): features ~ lam / pi texels
    big = anoise(h, w, pi * 5200 / tex, 1.5, 28.0, 71)               # slow rolls of the quilt
    rolls = anoise(h, w, pi * 3000 / tex, 3.0, 62.0, 72)             # long soft rolls (diagonal)
    rolls2 = anoise(h, w, pi * 2400 / tex, 2.6, -24.0, 73)
    crease = 1.0 - np.sqrt(anoise(h, w, pi * 2600 / tex, 3.5, 55.0, 74) ** 2 + 0.12)   # soft crests
    crease2 = 1.0 - np.sqrt(anoise(h, w, pi * 2200 / tex, 3.0, -38.0, 75) ** 2 + 0.12)
    hgt = 1.0 * big + 0.7 * rolls + 0.45 * rolls2 + 0.5 * crease + 0.3 * crease2
    hgt *= 520.0                                                     # world px of relief
    gy, gx = np.gradient(hgt, tex)
    nx, ny, nz = -gx, -gy, np.ones_like(hgt)
    nl = np.sqrt(nx ** 2 + ny ** 2 + nz ** 2)
    nx, ny, nz = nx / nl, ny / nl, nz / nl
    lx, ly, lz = -0.55, -0.62, 0.56                                  # the lamp: upper left, low
    ll = (lx ** 2 + ly ** 2 + lz ** 2) ** 0.5
    lam = np.clip((nx * lx + ny * ly + nz * lz) / ll, 0, 1)
    flat = lz / ll
    shade = 1.0 + 0.95 * (lam - flat)                                # 1.0 on flat cloth
    # valleys darker (a soft ambient occlusion: below the local mean height)
    lo = hgt
    from numpy.fft import fft2, ifft2, fftfreq
    fy = fftfreq(h)[:, None]
    fx = fftfreq(w)[None, :]
    blur = np.real(ifft2(fft2(lo) * np.exp(-((fx * 120) ** 2 + (fy * 120) ** 2))))
    ao = np.clip((lo - blur) / 520.0, -1.5, 1.5)
    shade *= 1.0 + 0.16 * ao
    shade = np.clip(shade, 0.45, 1.6)
    img = np.clip(shade * 128.0, 0, 255).astype(np.uint8)
    return _save(img, "folds.png", "L")


def paper(n=1024):
    fib = pnoise(n, n, 60.0, 14.0, 81) * 0.6 + pnoise(n, n, 14.0, 60.0, 82) * 0.4
    tooth = pnoise(n, n, 300.0, 300.0, 83)
    blot = pnoise(n, n, 3.0, 3.0, 84)
    k = 1.0 + 0.010 * fib + 0.012 * tooth + 0.012 * blot
    base = np.array((246, 243, 234), np.float32)
    img = base[None, None, :] * k[..., None]
    return _save(np.clip(img, 0, 255).astype(np.uint8), "paper.png", "RGB")


MAKERS = {"cotton.png": cotton, "folds.png": folds, "paper.png": paper}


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
