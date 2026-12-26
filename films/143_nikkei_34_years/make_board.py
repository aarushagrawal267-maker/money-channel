"""The textures of this film: THE HANGING SCROLL. scene.py draws the scrolls' shapes, the chart, the seals, the gold
leaf and every word; this file makes the surfaces (all tiled with drawImageRect, never an image shader).

Writes (once; --force redoes it) into assets/prep/:
  clay.png   the alcove wall (RGB, seamless): dark earthen clay plaster (juraku style), umber with a faint grey-green
             cast, fine sand grain, chopped straw fibres pressed into it, soft trowel clouds. 1024 px = CLAY_W world px.
  washi.png  hand-made paper (RGB, seamless): warm off-white with long kozo fibres (paler and darker strands), cloudy
             formation and a few bark flecks. 1024 px = WASHI_W world px.
  silk.png   the mounting brocade (RGB, seamless): deep moss-green silk, a fine twill weave and a small gold-thread
             pattern of interlocking circles (shippo). 512 px = SILK_W world px.
  gold.png   gold leaf (RGB, seamless): warm gold with the crinkles and square seams of beaten leaf. 512 px = GOLD_W.

    python3 films/143_nikkei_34_years/make_board.py [--force] [name ...]
"""
import pathlib
import sys

import numpy as np
from PIL import Image, ImageDraw

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

CLAY_W = 3000.0
WASHI_W = 2200.0
SILK_W = 700.0
GOLD_W = 900.0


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


def fibres(n, count, length, width, seed, horiz_bias=0.0):
    """A float mask (0..1) of thin straight-ish fibres, drawn wrapped so the tile stays seamless."""
    rng = np.random.default_rng(seed)
    big = Image.new("L", (n * 3, n * 3), 0)
    d = ImageDraw.Draw(big)
    for _ in range(count):
        x, y = rng.uniform(0, n), rng.uniform(0, n)
        a = rng.uniform(0, np.pi) if horiz_bias == 0 else rng.normal(0, horiz_bias)
        ln = rng.uniform(0.4, 1.0) * length
        v = int(rng.uniform(80, 255))
        w = max(1, int(round(rng.uniform(0.6, 1.0) * width)))
        dx, dy = np.cos(a) * ln / 2, np.sin(a) * ln / 2
        # a gentle bend through a midpoint
        mx, my = x + rng.normal(0, ln * 0.04), y + rng.normal(0, ln * 0.04)
        for ox in (0, n, 2 * n):
            for oy in (0, n, 2 * n):
                d.line([(x - dx + ox, y - dy + oy), (mx + ox, my + oy), (x + dx + ox, y + dy + oy)], fill=v, width=w)
    a = np.asarray(big, np.float32) / 255.0
    out = np.zeros((n, n), np.float32)
    for ox in (0, n, 2 * n):
        for oy in (0, n, 2 * n):
            out = np.maximum(out, a[oy:oy + n, ox:ox + n])
    return out


def clay(n=1024):
    base = np.array([58, 46, 37], np.float32)          # umber clay
    cloud = pnoise(n, n, 3.0, 3.0, 1) * 0.06 + pnoise(n, n, 9.0, 9.0, 2) * 0.05
    sand = pnoise(n, n, 260.0, 260.0, 3) * 0.06 + pnoise(n, n, 120.0, 120.0, 4) * 0.04
    k = 1 + cloud + sand
    img = base[None, None, :] * k[..., None]
    img[..., 1] += 2.0 * pnoise(n, n, 4.0, 4.0, 5)       # a faint grey-green cast in patches
    straw_l = fibres(n, 420, 34, 2, 6)                  # pale straw
    straw_d = fibres(n, 260, 26, 2, 7)                  # dark straw
    img = img * (1 - 0.35 * straw_l[..., None]) + np.array([128, 104, 70], np.float32) * (0.35 * straw_l[..., None])
    img *= (1 - 0.3 * straw_d)[..., None]
    rng = np.random.default_rng(8)
    grit = rng.random((n, n)) ** 60
    img *= (1 + 0.5 * grit)[..., None]
    return np.clip(img, 0, 255).astype(np.uint8)


def washi(n=1024):
    base = np.array([236, 228, 208], np.float32)
    form = pnoise(n, n, 5.0, 5.0, 11) * 0.025 + pnoise(n, n, 18.0, 18.0, 12) * 0.018   # cloudy formation
    grain = pnoise(n, n, 300.0, 300.0, 13) * 0.012
    k = 1 + form + grain
    img = base[None, None, :] * k[..., None]
    fl = fibres(n, 700, 160, 1, 14)                     # long paler kozo fibres
    fd = fibres(n, 260, 120, 1, 15)                     # darker strands
    img = img * (1 - 0.3 * fl[..., None]) + np.array([252, 249, 240], np.float32) * (0.3 * fl[..., None])
    img *= (1 - 0.1 * fd)[..., None]
    rng = np.random.default_rng(16)
    fleck = rng.random((n, n)) ** 5000                  # a few bark flecks
    img *= (1 - 0.35 * np.clip(fleck * 4, 0, 1))[..., None]
    return np.clip(img, 0, 255).astype(np.uint8)


def silk(n=512):
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    twill = np.sin((xx + yy) / n * 128 * 2 * np.pi) * 0.5 + 0.5
    base = np.array([44, 62, 50], np.float32)
    k = 1 + 0.06 * (twill - 0.5) + 0.03 * pnoise(n, n, 40.0, 40.0, 21)
    img = base[None, None, :] * k[..., None]
    # shippo: interlocking circles on a 4 x 4 grid (radius = half the pitch), thin gold thread
    p = n / 4
    r = p / 2 * 1.0
    m = np.zeros((n, n), np.float32)
    for cy in np.arange(0, n + p, p):
        for cx in np.arange(0, n + p, p):
            for oy, ox in ((0, 0), (p / 2, p / 2)):
                d = np.sqrt(((xx - cx - ox + n / 2) % n - n / 2) ** 2 + ((yy - cy - oy + n / 2) % n - n / 2) ** 2)
                m = np.maximum(m, np.clip(1 - np.abs(d - r) / 2.2, 0, 1))
    gold = np.array([176, 142, 72], np.float32)
    img = img * (1 - 0.55 * m[..., None]) + gold * (0.55 * m[..., None]) * (1 + 0.15 * twill[..., None])
    return np.clip(img, 0, 255).astype(np.uint8)


def gold(n=512):
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    base = np.array([214, 172, 82], np.float32)
    crinkle = pnoise(n, n, 30.0, 30.0, 31)
    ridges = np.abs(pnoise(n, n, 14.0, 14.0, 32))
    k = 1 + 0.10 * crinkle - 0.16 * np.clip(0.25 - ridges, 0, 1) * 4 + 0.06 * pnoise(n, n, 4.0, 4.0, 33)
    seam = np.zeros((n, n), np.float32)                 # square leaf seams every half tile
    for s in (0, n / 2):
        seam = np.maximum(seam, np.exp(-(((xx - s + n / 2) % n - n / 2) / 1.6) ** 2))
        seam = np.maximum(seam, np.exp(-(((yy - s + n / 2) % n - n / 2) / 1.6) ** 2))
    k *= 1 - 0.18 * seam
    img = base[None, None, :] * k[..., None]
    img[..., 0] += 18 * np.clip(crinkle, 0, 2)          # warm highlights
    return np.clip(img, 0, 255).astype(np.uint8)


MAKERS = {"clay.png": (clay, "RGB"), "washi.png": (washi, "RGB"), "silk.png": (silk, "RGB"), "gold.png": (gold, "RGB")}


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
