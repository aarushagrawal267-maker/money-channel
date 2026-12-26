"""The textures of this film: THE MOULD SHOP AFTER THE SHIFT. scene.py draws the steel mould wall, its seams, bolts
and clamps, the cut foam sheets and every perforation, label and number; this file makes the surfaces (all tiled or
placed with drawImageRect, never an image shader).

Writes (once; --force redoes it) into assets/prep/:
  steel.png   the mould wall (RGB, seamless): dark gunmetal plate brushed along x (long fine streaks), soft mottling,
              a few short scratches and faint oil haze. 1024 px = STEEL_W world px.
  foam.png    closed-cell foam (RGB grey around 128, seamless): soft cells and a fine speckle, laid over each sheet's
              colour with an overlay blend so the sheets read as moulded foam, not paint. 512 px = FOAM_W.

    python3 films/146_crocs_comeback/make_board.py [--force] [name ...]
"""
import pathlib
import sys

import numpy as np
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

STEEL_W = 4200.0                # world px per steel tile
FOAM_W = 1400.0                 # world px per foam tile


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


def steel(n=1024):
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    brush = pnoise(n, n, 420.0, 1.6, 41)               # long streaks along x
    brush2 = pnoise(n, n, 160.0, 4.0, 42)
    mott = pnoise(n, n, 4.0, 4.0, 43)
    haze = np.clip(pnoise(n, n, 2.5, 3.0, 44), 0, None)
    v = 1 + 0.045 * brush + 0.03 * brush2 + 0.06 * mott - 0.05 * haze
    # short scratches: thin bright lines at shallow angles (wrapped so the tile stays seamless)
    rng = np.random.default_rng(45)
    sc = np.zeros((n, n), np.float32)
    for _ in range(26):
        x0, y0 = rng.uniform(0, n, 2)
        ln = rng.uniform(30, 140)
        ang = rng.uniform(-0.35, 0.35)
        dx, dy = np.cos(ang), np.sin(ang)
        for ox in (-n, 0, n):
            for oy in (-n, 0, n):
                px, py = xx - x0 - ox, yy - y0 - oy
                along = px * dx + py * dy
                across = -px * dy + py * dx
                on = (along > 0) & (along < ln)
                sc += on * np.exp(-(across / 0.7) ** 2)
    v += 0.12 * np.clip(sc, 0, 1)
    base = np.array([62, 66, 70], np.float32)
    img = base[None, None, :] * v[..., None]
    return np.clip(img, 0, 255).astype(np.uint8)


def foam(n=512):
    """Closed cells: a cheap Worley-like pattern from jittered points (wrapped), plus speckle."""
    rng = np.random.default_rng(51)
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    g = 24                                             # cells per side
    pts = (np.stack(np.meshgrid(np.arange(g), np.arange(g)), -1).reshape(-1, 2) + rng.uniform(0.1, 0.9, (g * g, 2))) * (n / g)
    d1 = np.full((n, n), 1e9, np.float32)
    d2 = np.full((n, n), 1e9, np.float32)
    for (px, py) in pts:
        for ox in (-n, 0, n):
            for oy in (-n, 0, n):
                cx, cy = px + ox, py + oy
                if not (-n / g * 2 < cx < n + n / g * 2 and -n / g * 2 < cy < n + n / g * 2):
                    continue
                x0, x1 = int(max(0, cx - n / g * 2)), int(min(n, cx + n / g * 2))
                y0, y1 = int(max(0, cy - n / g * 2)), int(min(n, cy + n / g * 2))
                if x1 <= x0 or y1 <= y0:
                    continue
                d = np.hypot(xx[y0:y1, x0:x1] - cx, yy[y0:y1, x0:x1] - cy)
                sub1, sub2 = d1[y0:y1, x0:x1], d2[y0:y1, x0:x1]
                closer = d < sub1
                sub2[:] = np.where(closer, sub1, np.minimum(sub2, d))
                sub1[:] = np.where(closer, d, sub1)
    edge = np.clip((d2 - d1) / (n / g * 0.35), 0, 1)   # 0 on a cell wall, 1 inside
    cell = 0.55 + 0.45 * edge
    speck = pnoise(n, n, 200.0, 200.0, 52)
    soft = pnoise(n, n, 6.0, 6.0, 53)
    v = 128 + 22 * (cell - 0.8) + 5 * speck + 6 * soft
    img = np.repeat(v[..., None], 3, axis=2)
    return np.clip(img, 0, 255).astype(np.uint8)


MAKERS = {"steel.png": (steel, "RGB"), "foam.png": (foam, "RGB")}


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
