"""The textures of this film: THE NIGHT BILLING RUN. scene.py draws the line printers, the fanfold paper (green bars,
tractor holes, perforations, folds), the tape drives, the cabinets and every printed word; this file makes the surfaces
(all tiled or placed with drawImageRect, never an image shader).

Writes (once; --force redoes it) into assets/prep/:
  room.png    the machine-room wall (RGB, seamless): dark blue-grey painted steel cabinet panels with vertical seams,
              louvre slots and soft paint mottling. 1024 px = ROOM_W world px.
  paper.png   continuous-form paper (RGB, seamless): a warm off-white with fibres and faint calender streaks.
              512 px = PAPER_W world px. scene.py lays the green bars over it with a multiply blend.
  inkwear.png impact-printer ink (RGBA, seamless): alpha = where the ribbon left the paper bare (speckle, faint
              horizontal hammer streaks). 512 px = INK_W world px.

    python3 films/140_subscriptions_86_vs_219/make_board.py [--force] [name ...]
"""
import pathlib
import sys

import numpy as np
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

ROOM_W = 4800.0                 # world px per room tile
PAPER_W = 1500.0
INK_W = 1100.0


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


def room(n=1024):
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    mott = pnoise(n, n, 4.0, 4.0, 1)
    fine = pnoise(n, n, 90.0, 90.0, 2)
    base = np.array([20, 27, 36], np.float32)
    img = base[None, None, :] * (1 + 0.10 * mott + 0.04 * fine)[..., None]
    # four cabinet doors per tile: a dark seam, a lit bevel on the left of each door
    px = xx % (n / 4)
    seam = (px < 5).astype(np.float32)
    bevel = np.clip(1 - np.abs(px - 9) / 4, 0, 1)
    img *= (1 - 0.55 * seam)[..., None]
    img += (bevel * 9)[..., None]
    # louvre slots: bands of short horizontal slots in the lower and upper third of each door
    py = yy % (n / 2)
    slot_rows = (py > 360) & (py < 440)
    sy = (py % 14) < 5
    sx = ((px > 40) & (px < n / 4 - 40))
    slots = (slot_rows & sy & sx).astype(np.float32)
    img *= (1 - 0.6 * slots)[..., None]
    lip = (slot_rows & ((py % 14) == 5) & sx).astype(np.float32)
    img += (lip * 10)[..., None]
    # a horizontal door break every half tile
    hb = (np.abs(py - n / 2 + 2) < 2) | (py < 2)
    img *= (1 - 0.45 * hb)[..., None]
    img[..., 2] += 3.0
    return np.clip(img, 0, 255).astype(np.uint8)


def paper(n=512):
    fib = pnoise(n, n, 160.0, 18.0, 11)               # fibres, a little longer across (the web direction)
    mott = pnoise(n, n, 6.0, 6.0, 12)
    streak = pnoise(n, n, 3.0, 120.0, 13)             # faint calender streaks down the web
    v = 0.006 * fib + 0.009 * mott + 0.004 * streak
    base = np.array([247, 245, 236], np.float32)
    img = base[None, None, :] * (1 + v)[..., None]
    return np.clip(img, 0, 255).astype(np.uint8)


def inkwear(n=512):
    rng = np.random.default_rng(21)
    sp = rng.random((n, n)) ** 14                     # sparse bare specks
    sm = pnoise(n, n, 120.0, 120.0, 22)
    band = np.clip(pnoise(n, n, 40.0, 2.0, 23), 0, None)   # faint horizontal hammer streaks
    a = np.clip(sp * 1.2 + 0.06 * np.clip(sm, 0, None) + 0.05 * band, 0, 1)
    out = np.zeros((n, n, 4), np.float32)
    out[..., :3] = 255
    out[..., 3] = a * 255
    return np.clip(out, 0, 255).astype(np.uint8)


MAKERS = {"room.png": (room, "RGB"), "paper.png": (paper, "RGB"), "inkwear.png": (inkwear, "RGBA")}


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
