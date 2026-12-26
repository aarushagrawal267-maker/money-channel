"""The textures of this film: THE NIGHT CONTAINER TERMINAL, seen from straight above. scene.py draws the containers,
the calendar yard, the painted lettering, the light masts and every word; this file makes the surfaces they sit on
(tiled with drawImageRect, never an image shader).

Writes (once; --force redoes it) into assets/prep/:
  asphalt.png  wet terminal asphalt at night: aggregate speckle, tyre-polished lanes, oil stains, damp sheen patches,
               a few hairline cracks. 1024 px = ASPH_W world px, seamless.
  water.png    harbour water at night: slow broad swell and fine ripples, near black green. 1024 px = WATER_W, seamless.
  grime.png    rust and dirt for container roofs (RGBA: brown + alpha mottle). 512 px = GRIME_W, seamless.
  paint.png    worn road paint mask (RGBA, white; alpha 255 = paint intact). 512 px = PAINT_W, seamless.

    python3 films/131_news_us_china_truce/make_board.py [--force] [name ...]
"""
import pathlib
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

ASPH_W = 4096.0
WATER_W = 6144.0
GRIME_W = 2048.0
PAINT_W = 1536.0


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


def make_asphalt(n=1024):
    """Dark asphalt: fine aggregate (bright and dark chips), broad damp patches that shine a little, darker oil
    stains, faint tyre polish along the lanes (vertical), hairline cracks. Cool blue-grey, lit warm in the scene."""
    rng = np.random.default_rng(131)
    base = 0.30 + 0.05 * pnoise(n, n, 3.0, 3.0, 1) + 0.03 * pnoise(n, n, 14.0, 14.0, 2)
    chips = rng.random((n, n)).astype(np.float32)
    agg = np.where(chips > 0.985, 0.22, 0.0) + np.where(chips < 0.02, -0.12, 0.0)
    agg = np.asarray(Image.fromarray(((agg + 0.3) * 400).clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.7)),
                     np.float32) / 400 - 0.3
    fine = 0.035 * pnoise(n, n, 300.0, 300.0, 3)
    damp = np.clip(pnoise(n, n, 2.5, 2.5, 4) * 0.8 + pnoise(n, n, 7.0, 7.0, 5) * 0.4 - 0.2, 0, 2)
    oil = np.clip(pnoise(n, n, 5.0, 5.0, 6) - 1.3, 0, 2) * 0.12
    polish = 0.03 * (np.sin(np.linspace(0, 2 * np.pi * 2, n, endpoint=False))[None, :] ** 8)
    v = base + agg + fine - oil + 0.05 * damp + polish
    img = Image.fromarray((np.clip(v, 0, 1) * 255).astype(np.uint8))
    dr = ImageDraw.Draw(img)
    for _ in range(7):                                         # hairline cracks (kept off the tile edges)
        x, y = rng.uniform(80, n - 80), rng.uniform(80, n - 80)
        pts = [(x, y)]
        ang = rng.uniform(0, 2 * np.pi)
        for _ in range(int(rng.integers(5, 11))):
            ang += rng.normal(0, 0.6)
            x = float(np.clip(x + 14 * np.cos(ang), 20, n - 20)); y = float(np.clip(y + 14 * np.sin(ang), 20, n - 20))
            pts.append((x, y))
        dr.line(pts, fill=40, width=1)
    g = np.asarray(img, np.float32) / 255
    rgb = np.stack([g * 0.92, g * 0.96, g * 1.06], -1) * 120
    rgb += damp[..., None] * np.array([6.0, 7.0, 9.0])
    return _save(np.clip(rgb, 0, 255).astype(np.uint8), "asphalt.png")


def make_water(n=1024):
    """Harbour water at night: long low swell (mostly horizontal crests) and fine ripples; near black green-blue."""
    swell = pnoise(n, n, 6.0, 1.6, 21) * 0.6 + pnoise(n, n, 18.0, 5.0, 22) * 0.35
    rip = pnoise(n, n, 90.0, 30.0, 23) * 0.25
    crest = np.clip(swell + rip - 0.6, 0, 2) ** 1.5
    v = 0.18 + 0.05 * swell + 0.03 * rip
    rgb = np.stack([v * 50 + crest * 18, v * 80 + crest * 26, v * 92 + crest * 34], -1)
    return _save(np.clip(rgb, 0, 255).astype(np.uint8), "water.png")


def make_grime(n=512):
    """Rust and dirt over painted steel: brown, alpha = mottle with streaks running across the corrugation."""
    m = pnoise(n, n, 10.0, 10.0, 31) * 0.6 + pnoise(n, n, 40.0, 6.0, 32) * 0.5 + pnoise(n, n, 120.0, 120.0, 33) * 0.3
    a = np.clip(0.25 + 0.3 * m, 0, 1) ** 1.6 * 200
    img = np.zeros((n, n, 4), np.uint8)
    img[..., 0], img[..., 1], img[..., 2] = 96, 58, 34
    img[..., 3] = a.astype(np.uint8)
    return _save(img, "grime.png", "RGBA")


def make_paint(n=512):
    """Worn road paint: mostly intact, with tyre-scuffed flecks and patches of bare asphalt showing through."""
    m = pnoise(n, n, 30.0, 30.0, 41) * 0.6 + pnoise(n, n, 120.0, 120.0, 42) * 0.5 + pnoise(n, n, 6.0, 6.0, 43) * 0.4
    a = np.clip(1.4 + 0.55 * m, 0, 1)
    a = np.where(a < 0.35, 0.0, a)
    img = np.full((n, n, 4), 255, np.uint8)
    img[..., 3] = (a * 255).astype(np.uint8)
    return _save(img, "paint.png", "RGBA")


MAKERS = {"asphalt": make_asphalt, "water": make_water, "grime": make_grime, "paint": make_paint}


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
