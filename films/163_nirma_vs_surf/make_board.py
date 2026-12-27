"""The textures of this film: THE WASH LINE (a whitewashed rooftop wall in Ahmedabad on a bright morning, seen
straight on). scene.py draws the light, ropes, cloths, pegs, coins, basin, shadows and every word; this file makes
the surfaces (tiled with drawImageRect, never an image shader) and a few soft sprites.

Writes (once; --force redoes it) into assets/prep/:
  plaster.png  the wall (RGB, seamless): warm lime-washed plaster, patchy wash, trowel sweeps, pits and a few
               hairline cracks. 1024 px = PLASTER_W world px.
  weave.png    plain cotton weave (L, seamless, 256 px): multiplied over every cloth.
  concrete.png the ledge (L, seamless, 256 px): cement grain and pits.
  dapple.png   leaf shade of a neem tree (L, seamless, 512 px, 255 = sun): drifts slowly over the wall.
  shadow.png   a soft round contact shadow (RGBA, 128 px).
  rshadow.png  a soft rounded-rect shadow (RGBA, 256 x 128) for cloths and objects.

    python3 films/163_nirma_vs_surf/make_board.py [--force] [name ...]
"""
import math
import pathlib
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

PLASTER_W = 2300.0                 # world px covered by one plaster.png
LIME = (234, 228, 214)             # lime wash in sun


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


def _wrap_lines(n, segs, width, fill, blur):
    im = Image.new("L", (n, n), 0)
    d = ImageDraw.Draw(im)
    for pts in segs:
        for ox in (-n, 0, n):
            for oy in (-n, 0, n):
                d.line([(x + ox, y + oy) for x, y in pts], fill=fill, width=width)
    return np.asarray(im.filter(ImageFilter.GaussianBlur(blur)), np.float32) / 255.0


def plaster(n=1024):
    rng = np.random.default_rng(163)
    patch = pnoise(n, n, 2.2, 2.2, 31)                     # patchy whitewash coats
    mott = pnoise(n, n, 7.0, 7.0, 32)
    sand = pnoise(n, n, 260.0, 260.0, 33)                  # the sand in the lime
    fine = pnoise(n, n, 480.0, 480.0, 34)
    k = 1.0 + 0.011 * patch + 0.009 * mott + 0.03 * sand + 0.025 * fine
    img = np.array(LIME, np.float32)[None, None, :] * k[..., None]
    # warm / grey wash variation: some coats yellower, some greyer
    tint = pnoise(n, n, 3.0, 3.0, 35)
    img += np.stack([1.6 * tint, 0.7 * tint, -1.8 * tint], -1)
    # trowel sweeps: long soft arcs, slightly lighter edges
    segs = []
    for i in range(26):
        cx, cy, r = rng.uniform(0, n), rng.uniform(0, n), rng.uniform(120, 340)
        a0 = rng.uniform(0, 2 * math.pi)
        segs.append([(cx + r * math.cos(a0 + u * 0.9), cy + r * math.sin(a0 + u * 0.9) * 0.55) for u in np.linspace(0, 1, 18)])
    sw = _wrap_lines(n, segs, 3, 60, 2.2)
    img += sw[..., None] * 18.0
    # pits: tiny dark dots
    pits = np.zeros((n, n), np.float32)
    ys, xs = rng.integers(0, n, 900), rng.integers(0, n, 900)
    pits[ys, xs] = rng.uniform(0.4, 1.0, 900)
    pits = np.asarray(Image.fromarray((pits * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.9)), np.float32) / 255
    img *= (1 - 0.9 * pits)[..., None]
    # hairline cracks: jagged random walks
    segs = []
    for i in range(3):
        x, y = rng.uniform(0, n), rng.uniform(0, n)
        ang = rng.uniform(0, 2 * math.pi)
        pts = [(x, y)]
        for j in range(int(rng.integers(10, 26))):
            ang += rng.normal(0, 0.55)
            x += 9 * math.cos(ang); y += 9 * math.sin(ang)
            pts.append((x, y))
        segs.append(pts)
    cr = _wrap_lines(n, segs, 1, 255, 0.6)
    img *= (1 - 0.2 * cr)[..., None]
    return _save(np.clip(img, 0, 255).astype(np.uint8), "plaster.png", "RGB")


def weave(n=256):
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    p = 4.0                                                 # threads per 4 px
    wx = np.sin(xx * 2 * math.pi / p) * 0.5 + 0.5
    wy = np.sin(yy * 2 * math.pi / p) * 0.5 + 0.5
    over = ((np.floor(xx / p) + np.floor(yy / p)) % 2).astype(np.float32)
    w = over * wx + (1 - over) * wy
    slub = pnoise(n, n, 6.0, 90.0, 61) * 0.5 + pnoise(n, n, 90.0, 6.0, 62) * 0.5
    v = 238 + 10 * w + 6 * slub
    return _save(np.clip(v, 0, 255).astype(np.uint8), "weave.png", "L")


def concrete(n=256):
    rng = np.random.default_rng(71)
    a = pnoise(n, n, 40.0, 40.0, 72) * 0.5 + pnoise(n, n, 120.0, 120.0, 73) * 0.5
    v = 232 + 12 * a
    pits = np.zeros((n, n), np.float32)
    ys, xs = rng.integers(0, n, 160), rng.integers(0, n, 160)
    pits[ys, xs] = 1.0
    pits = np.asarray(Image.fromarray((pits * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8)), np.float32) / 255
    v *= 1 - 0.5 * pits
    return _save(np.clip(v, 0, 255).astype(np.uint8), "concrete.png", "L")


def dapple(n=512):
    rng = np.random.default_rng(81)
    im = Image.new("L", (n, n), 0)
    d = ImageDraw.Draw(im)
    for i in range(70):                                    # clusters of small leaves
        cx, cy = rng.uniform(0, n), rng.uniform(0, n)
        for j in range(int(rng.integers(5, 14))):
            x, y = cx + rng.normal(0, 26), cy + rng.normal(0, 18)
            rx, ry = rng.uniform(6, 15), rng.uniform(3, 7)
            for ox in (-n, 0, n):
                for oy in (-n, 0, n):
                    d.ellipse([x - rx + ox, y - ry + oy, x + rx + ox, y + ry + oy], fill=255)
    a = np.asarray(im.filter(ImageFilter.GaussianBlur(7)), np.float32) / 255.0
    v = 255 * (1 - 0.85 * np.clip(a * 1.6, 0, 1))
    return _save(np.clip(v, 0, 255).astype(np.uint8), "dapple.png", "L")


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


MAKERS = dict(plaster=plaster, weave=weave, concrete=concrete, dapple=dapple, shadow=shadow, rshadow=rshadow)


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
