"""The textures of this film: THE COLD STORE. A walk-in freezer at night: embossed ("stucco") aluminium cold-store
panels, frost, clear ice. scene.py draws the panels' seams, the pipes, lamps, ice block, thermometers, tags, door and
every word; this file makes the seamless textures they sit on (tiled with drawImageRect, never an image shader).

Writes (once; --force redoes it) into assets/prep/:
  steel.png  stucco-embossed aluminium of a cold-store panel, dark blue-grey, lit from above: a pebbled relief of
             overlapping round dimples, very fine grain. 1024 px = 2048 world px, seamless.
  frost.png  hoar frost (RGBA): feathery white crystals, dense in clumps and thin between them, with a few bright
             facets that catch the lamp. 512 px = 1024 world px, seamless.
  ice.png    the inside of a block of clear ice (RGBA, not tiled): milky veils, a few crack planes, trapped
             bubbles. 1024 x 640 px, drawn over the frozen photo.

    python3 films/128_costco_hot_dog/make_board.py [--force] [name ...]
"""
import pathlib
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

STEEL_W = 2048.0         # world px of one steel tile
FROST_W = 1024.0         # world px of one frost tile


def pnoise(h, w, sy, sx, seed):
    """Periodic (tileable) noise, unit std: sy / sx = cut-off in cycles across the tile (anisotropic)."""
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


def make_steel(n=1024):
    """Stucco emboss: a height field of round dimples (periodic), shaded by a light from above-left."""
    rng = np.random.default_rng(11)
    h = np.zeros((n, n), np.float32)
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    for _ in range(2600):
        cx, cy = rng.uniform(0, n, 2)
        r = rng.uniform(6.0, 15.0)
        x0, x1 = int(cx - 2 * r), int(cx + 2 * r) + 1
        y0, y1 = int(cy - 2 * r), int(cy + 2 * r) + 1
        ys = np.arange(y0, y1) % n
        xs = np.arange(x0, x1) % n
        dy = (np.arange(y0, y1) - cy)[:, None]
        dx = (np.arange(x0, x1) - cx)[None, :]
        bump = np.exp(-(dx ** 2 + dy ** 2) / (2 * (0.6 * r) ** 2)) * rng.uniform(0.6, 1.0)
        h[np.ix_(ys, xs)] = np.maximum(h[np.ix_(ys, xs)], bump)
    h += pnoise(n, n, 3.0, 3.0, 12) * 0.08 + pnoise(n, n, 200.0, 200.0, 13) * 0.04
    gy = (np.roll(h, -1, 0) - np.roll(h, 1, 0)) * 0.5
    gx = (np.roll(h, -1, 1) - np.roll(h, 1, 1)) * 0.5
    shade = -(gx * 0.55 + gy * 0.85) * 2.2                     # light from the upper left
    cloud = pnoise(n, n, 2.0, 2.0, 14) * 0.5                   # broad tonal drift of the sheet
    v = shade + cloud * 0.35
    base = np.array([34.0, 42.0, 50.0])
    tint = np.array([0.92, 1.0, 1.08])
    img = base[None, None, :] + (v[..., None] * 15.0) * tint[None, None, :]
    return _save(np.clip(img, 0, 255).astype(np.uint8), "steel.png")


def make_frost(n=512):
    """Hoar frost: clumpy coverage (low-frequency) times feathery crystals (high-frequency ridges)."""
    clump = pnoise(n, n, 3.5, 3.5, 21) * 0.7 + pnoise(n, n, 10.0, 10.0, 22) * 0.45
    ridge = 1.0 - np.abs(pnoise(n, n, 60.0, 60.0, 23))                      # thin bright ridges
    ridge2 = 1.0 - np.abs(pnoise(n, n, 140.0, 140.0, 24))
    feather = np.clip(ridge, 0, 1) ** 3 * 0.65 + np.clip(ridge2, 0, 1) ** 4 * 0.5
    cov = np.clip(0.5 + 0.38 * clump, 0, 1)
    a = np.clip(cov * (0.30 + 0.85 * feather), 0, 1)
    rng = np.random.default_rng(25)                                         # facets that catch the light
    sp = np.zeros((n, n), np.float32)
    idx = rng.integers(0, n, (900, 2))
    sp[idx[:, 0], idx[:, 1]] = rng.uniform(0.5, 1.0, 900)
    sp = np.asarray(Image.fromarray((sp * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8)), np.float32) / 255 * 3
    a = np.clip(a + sp * cov, 0, 1)
    rgb = np.stack([212 + 30 * feather, 228 + 22 * feather, 240 + 15 * feather], -1)
    img = np.concatenate([np.clip(rgb, 0, 255), (a * 255)[..., None]], -1)
    return _save(img.astype(np.uint8), "frost.png", "RGBA")


def make_ice(w=1024, h=640):
    """Inside a block of clear ice: milky veils, crack planes, bubbles. Mostly transparent."""
    rng = np.random.default_rng(31)
    veil = pnoise(h, w, 4.0, 6.0, 32) * 0.6 + pnoise(h, w, 14.0, 20.0, 33) * 0.3
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    edge = np.minimum(np.minimum(xx, w - 1 - xx) / w, np.minimum(yy, h - 1 - yy) / h)
    milky = np.clip(0.10 + 0.10 * veil + 0.55 * np.exp(-edge / 0.045), 0, 1)       # cloudier near the faces
    a = milky
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    for _ in range(9):                                                          # crack planes: jagged polylines
        x, y = rng.uniform(0.05 * w, 0.95 * w), rng.uniform(0.05 * h, 0.95 * h)
        ang = rng.uniform(0, np.pi)
        pts = [(x, y)]
        for _k in range(int(rng.integers(5, 12))):
            ang += rng.normal(0, 0.45)
            step = rng.uniform(14, 40)
            x, y = x + np.cos(ang) * step, y + np.sin(ang) * step
            pts.append((x, y))
        d.line(pts, fill=(255, 255, 255, int(rng.uniform(90, 170))), width=int(rng.integers(1, 3)))
    for _ in range(140):                                                        # bubbles
        x, y = rng.uniform(0, w), rng.uniform(0, h)
        r = rng.uniform(1.5, 6.0) if rng.random() < 0.9 else rng.uniform(7, 13)
        d.ellipse([x - r, y - r, x + r, y + r], outline=(255, 255, 255, 150), width=1)
        d.ellipse([x - r * 0.5, y - r * 0.6, x - r * 0.1, y - r * 0.2], fill=(255, 255, 255, 190))
    cr = np.asarray(img.filter(ImageFilter.GaussianBlur(0.6)), np.float32)
    rgb = np.stack([226 + 0 * a, 240 + 0 * a, 248 + 0 * a], -1)
    alpha = np.clip(a * 255 * 0.9 + cr[..., 3], 0, 255)
    out = np.concatenate([rgb, alpha[..., None]], -1)
    return _save(np.clip(out, 0, 255).astype(np.uint8), "ice.png", "RGBA")


MAKERS = {"steel": make_steel, "frost": make_frost, "ice": make_ice}


def make(force=False, names=None):
    for name, fn in MAKERS.items():
        if names and name not in names:
            continue
        if force or not (PREP / f"{name}.png").exists():
            fn()


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    make(force="--force" in sys.argv, names=args or None)
    print("textures in", PREP)
