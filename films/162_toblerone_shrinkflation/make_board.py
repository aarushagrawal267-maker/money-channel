"""The textures of this film: THE AISLE AFTER HOURS (a supermarket chocolate shelf at night, seen straight on).
scene.py draws the light, shelves, labels, cartons, coins and every word; this file makes the surfaces (tiled with
drawImageRect, never an image shader) and a few soft sprites.

Writes (once; --force redoes it) into assets/prep/:
  steel.png    the gondola's back panel (RGB, seamless): blue-grey powder-coated steel with an orange-peel texture,
               faint horizontal panel seams every half tile and a few scuffs. 1024 px = PANEL_W world px.
  epaper.png   e-paper grain (L, seamless, 256 px): the faint mottle of an electronic shelf label; multiplied over
               labels and the receipt.
  card.png     printed card / thermal paper fibre (L, seamless, 256 px).
  shadow.png   a soft round contact shadow (RGBA, 128 px).
  rshadow.png  a soft rounded-rect shadow (RGBA, 256 x 128) for labels, cartons, cards.

    python3 films/162_toblerone_shrinkflation/make_board.py [--force] [name ...]
"""
import math
import pathlib
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

PANEL_W = 1400.0                   # world px covered by one steel.png
STEEL = (54, 60, 68)               # the back panel under night light (blue-grey)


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


def steel(n=1024):
    rng = np.random.default_rng(162)
    drift = pnoise(n, n, 1.6, 1.6, 21)
    mott = pnoise(n, n, 9.0, 9.0, 22)
    peel = pnoise(n, n, 150.0, 150.0, 23)                      # orange peel
    fine = pnoise(n, n, 400.0, 400.0, 24)
    k = 1.0 + 0.08 * drift + 0.05 * mott + 0.05 * peel + 0.05 * fine
    img = np.array(STEEL, np.float32)[None, None, :] * k[..., None]
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32) + 0.5
    # panel seams: a dark hairline with a lit lower lip, every half tile
    for ry in (n * 0.25, n * 0.75):
        d = ((yy - ry) + n / 2) % n - n / 2
        img *= (1 - 0.35 * np.exp(-(d / 1.4) ** 2))[..., None]
        img += (np.exp(-((d - 2.6) / 1.1) ** 2) * 9.0)[..., None]
    # scuffs (short pale strokes) and a few darker rub marks
    sc = Image.new("L", (n, n), 0)
    d = ImageDraw.Draw(sc)
    for i in range(70):
        x, y = rng.uniform(0, n), rng.uniform(0, n)
        ang = rng.normal(0.0, 0.25)
        ln = rng.uniform(10, 70)
        x1, y1 = x + ln * math.cos(ang), y + ln * math.sin(ang)
        for ox in (-n, 0, n):
            for oy in (-n, 0, n):
                d.line([x + ox, y + oy, x1 + ox, y1 + oy], fill=int(rng.integers(8, 22)), width=1)
    sc = np.asarray(sc.filter(ImageFilter.GaussianBlur(0.7)), np.float32) / 255.0
    img += sc[..., None] * np.array([60, 64, 70], np.float32)[None, None, :]
    return _save(np.clip(img, 0, 255).astype(np.uint8), "steel.png", "RGB")


def epaper(n=256):
    a = pnoise(n, n, 60.0, 60.0, 41) * 0.5 + pnoise(n, n, 14.0, 14.0, 42) * 0.5
    v = 240 + 7 * a
    return _save(np.clip(v, 0, 255).astype(np.uint8), "epaper.png", "L")


def card(n=256):
    a = pnoise(n, n, 90.0, 90.0, 51) * 0.45 + pnoise(n, n, 20.0, 20.0, 52) * 0.35 + pnoise(n, n, 5.0, 70.0, 53) * 0.3
    v = 242 + 8 * a
    return _save(np.clip(v, 0, 255).astype(np.uint8), "card.png", "L")


def shadow(n=128):
    yy, xx = (np.mgrid[0:n, 0:n].astype(np.float32) + 0.5) / n - 0.5
    r = np.hypot(xx, yy) / 0.5
    a = np.clip(1 - r, 0, 1) ** 1.6 * 235
    arr = np.dstack([np.zeros((n, n, 3), np.float32), a]).astype(np.uint8)
    return _save(arr, "shadow.png", "RGBA")


def rshadow(w=256, h=128):
    yy, xx = (np.mgrid[0:h, 0:w].astype(np.float32) + 0.5)
    dx = np.maximum(np.abs(xx - w / 2) - (w / 2 - 0.22 * h), 0)
    dy = np.maximum(np.abs(yy - h / 2) - (h / 2 - 0.22 * h), 0)
    d = np.hypot(dx, dy) / (0.22 * h)
    a = np.clip(1 - d, 0, 1) ** 1.8 * 220
    arr = np.dstack([np.zeros((h, w, 3), np.float32), a]).astype(np.uint8)
    return _save(arr, "rshadow.png", "RGBA")


MAKERS = dict(steel=steel, epaper=epaper, card=card, shadow=shadow, rshadow=rshadow)


def make(force=False, names=None):
    for k, fn in MAKERS.items():
        if names and k not in names:
            continue
        if force or not (PREP / f"{k}.png").exists():
            fn()


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    make(force="--force" in sys.argv, names=args or None)
    print("made:", ", ".join(sorted(p.name for p in PREP.glob("*.png"))))
