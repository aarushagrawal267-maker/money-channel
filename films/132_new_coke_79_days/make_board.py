"""The textures of this film: THE BOTTLING LINE AT NIGHT, seen side-on. scene.py draws the conveyors, the bottles,
the inspection light panels, the pipes, valves, the phone, the caps and every word; this file makes the surfaces they
sit on (tiled with drawImageRect, never an image shader).

Writes (once; --force redoes it) into assets/prep/:
  hall.png      the back wall of the bottling hall at night: dark blue-grey painted concrete, broad mottle, faint
                vertical formwork seams and tie holes, a little damp at the foot. 1024 px = HALL_W world px, seamless.
  diffuser.png  the acrylic diffuser of an inspection light panel (RGBA: white with a fine prism-dot grid and a soft
                mottle in alpha), laid over the panel's cool glow. 512 px = DIFF_W world px, seamless.
  brushed.png   brushed stainless steel (RGB, grey streaks running left-right). 512 px = BRUSH_W world px, seamless.

    python3 films/132_new_coke_79_days/make_board.py [--force] [name ...]
"""
import pathlib
import sys

import numpy as np
from PIL import Image, ImageFilter

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

HALL_W = 4096.0
DIFF_W = 900.0
BRUSH_W = 1400.0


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


def make_hall(n=1024):
    """Dark painted concrete: broad mottle, fine grit, faint vertical formwork seams (two per tile) with tie holes."""
    rng = np.random.default_rng(132)
    v = 0.30 + 0.05 * pnoise(n, n, 2.5, 2.5, 1) + 0.025 * pnoise(n, n, 12.0, 12.0, 2) + 0.02 * pnoise(n, n, 260.0, 260.0, 3)
    for sx in (n // 4, 3 * n // 4):                            # formwork seams
        v[:, sx - 1:sx + 1] -= 0.06
        v[:, sx + 1:sx + 2] += 0.025
    for sy in (n // 8, 5 * n // 8):                            # horizontal board joints, fainter
        v[sy:sy + 1, :] -= 0.03
    for sx in (n // 8, 3 * n // 8, 5 * n // 8, 7 * n // 8):     # tie holes
        for sy in (n // 4, 3 * n // 4):
            yy, xx = np.ogrid[-6:7, -6:7]
            m = (xx ** 2 + yy ** 2) <= 20
            v[sy - 6:sy + 7, sx - 6:sx + 7][m] -= 0.08
    chips = rng.random((n, n)).astype(np.float32)
    v += np.where(chips > 0.992, 0.05, 0.0) - np.where(chips < 0.006, 0.05, 0.0)
    v = np.asarray(Image.fromarray((np.clip(v, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6)), np.float32) / 255
    rgb = np.stack([v * 0.80, v * 0.90, v * 1.10], -1) * 92
    return _save(np.clip(rgb, 0, 255).astype(np.uint8), "hall.png")


def make_diffuser(n=512):
    """Acrylic diffuser: a fine grid of prism dots (alpha) over a soft mottle; white."""
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    per = n / 32.0
    dots = (np.cos(2 * np.pi * xx / per) * np.cos(2 * np.pi * yy / per) + 1) / 2
    mott = pnoise(n, n, 4.0, 4.0, 11) * 0.5 + pnoise(n, n, 30.0, 30.0, 12) * 0.3
    a = np.clip(0.10 + 0.10 * dots ** 3 + 0.05 * mott, 0, 1)
    img = np.full((n, n, 4), 255, np.uint8)
    img[..., 3] = (a * 255).astype(np.uint8)
    return _save(img, "diffuser.png", "RGBA")


def make_brushed(n=512):
    """Brushed stainless: long horizontal streaks, a little fine noise; mid grey (tinted by the scene)."""
    s = pnoise(n, n, 260.0, 1.2, 21) * 0.6 + pnoise(n, n, 60.0, 0.8, 22) * 0.5 + pnoise(n, n, 400.0, 400.0, 23) * 0.15
    v = 0.62 + 0.07 * s
    rgb = np.stack([v * 0.97, v * 1.0, v * 1.04], -1) * 255
    return _save(np.clip(rgb, 0, 255).astype(np.uint8), "brushed.png")


MAKERS = {"hall": make_hall, "diffuser": make_diffuser, "brushed": make_brushed}


def make(force=False, names=None):
    for name, fn in MAKERS.items():
        if names and name not in names:
            continue
        if force or not (PREP / f"{name}.png").exists():
            fn()


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("-")]
    make(force="--force" in sys.argv, names=args or None)
    print("textures in", PREP)
