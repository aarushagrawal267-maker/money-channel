"""The textures of this film: THE HIGH PASS. scene.py draws the mountain's shape, the road, the lights, the signs and
every word; this file makes the surfaces (all tiled with drawImageRect, never an image shader).

Writes (once; --force redoes it) into assets/prep/:
  scree.png   the mountain slope at night (RGB, seamless): dark slate-blue scree, cloudy patches of finer and coarser
              rubble, gravel speckle and scattered stones with a cold moonlit top edge. 1024 px = SCREE_W world px.
  tarmac.png  the road surface (RGB, seamless): dark asphalt with fine pale aggregate. 512 px = TARMAC_W world px.
  wear.png    paint wear for the words painted on the rock (L, seamless): 0 = paint, 255 = worn off. 512 px = WEAR_W.
  relief.png  large-scale light and shade (L, 128 = none), stretched once over the whole mountain (RELIEF_RECT).

    python3 films/144_royal_enfield_comeback/make_board.py [--force] [name ...]
"""
import pathlib
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

SCREE_W = 2600.0
TARMAC_W = 700.0
WEAR_W = 1400.0
RELIEF_RECT = (-18000.0, -26000.0, 18000.0, 10000.0)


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


def stones(n, count, rmin, rmax, seed):
    """(shade, rim) float masks of irregular stones, drawn wrapped so the tile stays seamless. shade darkens a stone's
    lower right, rim lights its upper-left edge (moonlight)."""
    rng = np.random.default_rng(seed)
    big_s = Image.new("L", (n * 3, n * 3), 0)
    big_r = Image.new("L", (n * 3, n * 3), 0)
    ds, dr = ImageDraw.Draw(big_s), ImageDraw.Draw(big_r)
    for _ in range(count):
        x, y = rng.uniform(0, n), rng.uniform(0, n)
        r = rng.uniform(rmin, rmax)
        k = int(rng.integers(5, 9))
        ang = np.sort(rng.uniform(0, 2 * np.pi, k))
        rr = r * rng.uniform(0.7, 1.15, k)
        pts = [(np.cos(a) * q, np.sin(a) * q * 0.8) for a, q in zip(ang, rr)]
        for ox in (0, n, 2 * n):
            for oy in (0, n, 2 * n):
                poly = [(x + px + ox, y + py + oy) for px, py in pts]
                ds.polygon(poly, fill=int(rng.uniform(120, 230)))
                rim = [(x + px * 0.92 - r * 0.12 + ox, y + py * 0.92 - r * 0.14 + oy) for px, py in pts]
                dr.polygon(rim, fill=255)
    s = np.asarray(big_s, np.float32) / 255.0
    r_ = np.asarray(big_r, np.float32) / 255.0
    out_s = np.zeros((n, n), np.float32)
    out_r = np.zeros((n, n), np.float32)
    for ox in (0, n, 2 * n):
        for oy in (0, n, 2 * n):
            out_s = np.maximum(out_s, s[oy:oy + n, ox:ox + n])
            out_r = np.maximum(out_r, r_[oy:oy + n, ox:ox + n])
    rim = np.clip(out_r - (out_s > 0) * 0.0, 0, 1) * (out_s > 0)   # the stone's lit part
    return out_s, rim


def scree(n=1024):
    base = np.array([40, 45, 56], np.float32)          # slate blue-grey at night
    cloud = pnoise(n, n, 2.5, 2.5, 1) * 0.10 + pnoise(n, n, 7.0, 7.0, 2) * 0.07
    grit = pnoise(n, n, 300.0, 300.0, 3) * 0.10 + pnoise(n, n, 120.0, 120.0, 4) * 0.07
    k = 1 + cloud + grit
    img = base[None, None, :] * k[..., None]
    img[..., 2] += 3.0 * pnoise(n, n, 3.0, 3.0, 5)      # cooler and warmer patches
    img[..., 0] += 2.0 * pnoise(n, n, 3.5, 3.5, 6)
    for cnt, r0, r1, sd, dark, lit in ((900, 3, 7, 7, 0.30, 0.22), (260, 7, 15, 8, 0.36, 0.26), (60, 14, 26, 9, 0.40, 0.3)):
        s, rim = stones(n, cnt, r0, r1, sd)
        img *= (1 - dark * (s > 0) * (1 - rim))[..., None]
        img += np.array([150, 160, 182], np.float32)[None, None, :] * (0.35 * lit * rim)[..., None]
    rng = np.random.default_rng(10)
    spark = rng.random((n, n)) ** 80                    # a few glints of mica
    img *= (1 + 0.6 * spark)[..., None]
    return np.clip(img, 0, 255).astype(np.uint8)


def tarmac(n=512):
    base = np.array([31, 31, 35], np.float32)
    k = 1 + pnoise(n, n, 4.0, 4.0, 21) * 0.05 + pnoise(n, n, 200.0, 200.0, 22) * 0.10
    img = base[None, None, :] * k[..., None]
    rng = np.random.default_rng(23)
    agg = rng.random((n, n)) ** 30
    img += (agg * 55)[..., None]
    pot = np.clip(pnoise(n, n, 6.0, 6.0, 24) - 1.9, 0, 1)   # rare patched spots
    img *= (1 - 0.25 * pot)[..., None]
    return np.clip(img, 0, 255).astype(np.uint8)


def wear(n=512):
    a = pnoise(n, n, 60.0, 60.0, 31) + 0.6 * pnoise(n, n, 160.0, 160.0, 32)
    m = np.clip((a - 1.15) * 1.3, 0, 1)                 # worn flecks
    rng = np.random.default_rng(33)
    m = np.maximum(m, (rng.random((n, n)) ** 40) * 0.9)
    img = Image.fromarray((m * 255).astype(np.uint8), "L").filter(ImageFilter.GaussianBlur(0.6))
    return np.asarray(img)


def relief(n=256):
    """Large-scale light and shade over the whole mountain (not tiled: stretched once over it), so the scree tile's
    repeat never shows: gullies, ridges and patches. L: 128 = no change."""
    a = pnoise(n, n, 4.0, 4.0, 41) * 0.7 + pnoise(n, n, 9.0, 9.0, 42) * 0.3
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32) / n
    a += 0.4 * np.sin((xx * 1.0 + yy * 2.2) * 2 * np.pi * 1.5) * pnoise(n, n, 2.5, 2.5, 44)   # diagonal gullies
    a = np.clip(128 + 26 * a, 0, 255).astype(np.uint8)
    return a


MAKERS = {"scree.png": (scree, "RGB"), "tarmac.png": (tarmac, "RGB"), "wear.png": (wear, "L"),
          "relief.png": (relief, "L")}


def make(force=False, names=None):
    for name, (fn, mode) in MAKERS.items():
        if names and name not in names:
            continue
        if force or not (PREP / name).exists():
            _save(fn(), name, mode)


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    make("--force" in sys.argv, [a if a.endswith(".png") else a + ".png" for a in args] or None)
    for name in MAKERS:
        print(PREP / name)
