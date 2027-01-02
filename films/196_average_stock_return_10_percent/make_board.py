"""The surfaces of this film: THE CHALK CELLAR BY CANDLELIGHT (a wine cellar cut into pale chalk, seen straight on at
night). scene.py draws the story (the oak rack and its 98 bottles, the branded oak planks, barrel head and crate ends,
the cream cellar tags, brass, candles, the light); this file makes the textures, all tiled with drawImageRect (never an
image shader). Nothing here carries a word, a logo or a brand.

World geometry (world px; x right, y down): the wall runs about x -7000 .. 6500 and y -3000 .. 14000; the left column of
boards is centred at XL, the rack at XR.

Writes (once; --force redoes it) into assets/prep/:
  wall.png     pale chalk cut by hand, seamless: cream-grey limestone, rows of pick marks (short gouges with a dark
               lower lip), flint specks, candle soot and damp blooms. WALL_TILE world px per tile, RGB.
  oak.png      oak boards (grey, seamless, 1024 px): long grain along x, medullary flecks, a few pores; multiplied over
               each board's colour.
  paper.png    cream tag card (grey, seamless, 512 px): fibre, faint mottling.
  char.png     charring for the branded type (grey, seamless, 512 px): uneven burn depth.
  rshadow.png  a soft rounded-rect contact shadow (RGBA, 256 x 128).
  disc.png     a soft round shadow (RGBA, 128 x 128).

    python3 films/196_average_stock_return_10_percent/make_board.py [--force] [name ...]
"""
import pathlib
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

XL, XR = -3300.0, 1900.0                   # left column of boards, the rack's cubbies
WALL_TILE = 5200.0                         # world px per wall tile
WALL_TEX = 2048                            # texels per tile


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
    tmp.replace(out)                          # atomic: render workers may call make() at once
    return out


def wall():
    n = WALL_TEX
    rng = np.random.default_rng(196)
    base = np.array((206, 196, 174), np.float32)
    img = np.ones((n, n, 3), np.float32) * base
    # large soft mottling of the chalk, a cooler grey in places
    mot = pnoise(n, n, 5, 5, 1)
    img *= (1 + 0.055 * mot)[..., None]
    img += np.array((-6, -3, 3), np.float32) * np.clip(pnoise(n, n, 3, 3, 2), 0, None)[..., None]
    img *= (1 + 0.025 * pnoise(n, n, 60, 60, 3) + 0.018 * pnoise(n, n, 300, 300, 4))[..., None]
    # pick marks: short curved gouges in loose diagonal rows, each a shaded groove (light upper lip, dark lower lip)
    dark = Image.new("L", (n, n), 0)
    lite = Image.new("L", (n, n), 0)
    dd, dl = ImageDraw.Draw(dark), ImageDraw.Draw(lite)
    rows = 26
    for r in range(rows):
        y0 = (r + 0.5) * n / rows
        x = rng.uniform(0, 60)
        while x < n:
            ln = rng.uniform(40, 95)
            ang = np.radians(rng.normal(-38 if (r % 2) else 38, 8))
            cx, cy = x, y0 + rng.normal(0, 9)
            dx, dy = np.cos(ang) * ln / 2, np.sin(ang) * ln / 2
            w = int(rng.uniform(3, 7))
            v = int(rng.uniform(70, 150))
            for ox in (-n, 0, n):
                for oy in (-n, 0, n):
                    a = (cx - dx + ox, cy - dy + oy)
                    b = (cx + dx + ox, cy + dy + oy)
                    dd.line([(a[0], a[1] + w * 0.7), (b[0], b[1] + w * 0.7)], fill=v, width=w)
                    dl.line([(a[0], a[1] - w * 0.5), (b[0], b[1] - w * 0.5)], fill=int(v * 0.6), width=max(2, w - 2))
            x += rng.uniform(34, 70)
    dk = np.asarray(dark.filter(ImageFilter.GaussianBlur(2.2)), np.float32) / 255
    lt = np.asarray(lite.filter(ImageFilter.GaussianBlur(1.6)), np.float32) / 255
    img *= (1 - 0.30 * dk)[..., None]
    img += lt[..., None] * np.array((22, 20, 16), np.float32)
    # flint specks (dark grey nodules) and a few chalk crumbs
    fl = np.clip(pnoise(n, n, 260, 260, 5) - 2.9, 0, 1)
    img = img * (1 - 0.7 * fl[..., None]) + np.array((70, 70, 72), np.float32) * 0.7 * fl[..., None]
    cr = np.clip(pnoise(n, n, 420, 420, 6) - 3.0, 0, 1)
    img += cr[..., None] * 40
    # candle soot: soft dark streaks drifting up, and damp blooms (greenish grey)
    soot = np.clip(pnoise(n, n, 2.5, 7, 7) - 0.6, 0, None)
    img *= (1 - 0.16 * np.clip(soot, 0, 1.6))[..., None]
    damp = np.clip(pnoise(n, n, 4, 4, 8) - 1.1, 0, None)
    img = img * (1 - 0.12 * damp[..., None]) + np.array((120, 128, 110), np.float32) * 0.12 * damp[..., None]
    return _save(np.clip(img, 0, 255).astype(np.uint8), "wall.png", "RGB")


def oak(n=1024):
    """Oak boards: grain along x (long streaks), wavy growth lines, medullary flecks, pores."""
    y = np.mgrid[0:n, 0:n][0].astype(np.float32)
    warp = 18 * pnoise(n, n, 3, 2, 10)
    rings = np.sin(2 * np.pi * ((y + warp) / n * 34)) * 0.5 + 0.5
    rings = rings ** 3
    streak = pnoise(n, n, 160, 3, 11)
    fine = pnoise(n, n, 420, 18, 12)
    a = 0.86 + 0.07 * rings + 0.05 * streak + 0.03 * fine + 0.03 * pnoise(n, n, 6, 2, 13)
    fleck = np.clip(pnoise(n, n, 90, 30, 14) - 2.2, 0, 1)
    a += 0.07 * fleck
    pores = np.clip(pnoise(n, n, 500, 60, 15) - 2.4, 0, 1)
    a -= 0.12 * pores
    return _save(np.stack([(np.clip(a, 0, 1) * 255).astype(np.uint8)] * 3, -1), "oak.png", "RGB")


def paper(n=512):
    fib = pnoise(n, n, 200, 200, 20)
    a = 0.955 + 0.02 * fib + 0.02 * pnoise(n, n, 8, 8, 21) + 0.01 * pnoise(n, n, 60, 20, 22)
    dots = np.clip(pnoise(n, n, 240, 240, 23) - 3.0, 0, 1)
    a -= 0.12 * dots
    return _save(np.stack([(np.clip(a, 0, 1) * 255).astype(np.uint8)] * 3, -1), "paper.png", "RGB")


def char(n=512):
    """Burn depth for the branded type: 1 = deep black char, lighter where the iron pressed less."""
    a = 0.82 + 0.10 * pnoise(n, n, 30, 30, 30) + 0.08 * pnoise(n, n, 120, 60, 31)
    cracks = np.abs(pnoise(n, n, 40, 40, 32))
    a -= 0.10 * np.exp(-(cracks / 0.06) ** 2)
    return _save(np.stack([(np.clip(a, 0, 1) * 255).astype(np.uint8)] * 3, -1), "char.png", "RGB")


def rshadow(w=256, h=128):
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).rounded_rectangle([w * 0.12, h * 0.2, w * 0.88, h * 0.8], radius=h * 0.1, fill=255)
    m = m.filter(ImageFilter.GaussianBlur(h * 0.12))
    img = np.zeros((h, w, 4), np.uint8)
    img[..., 3] = np.asarray(m)
    return _save(img, "rshadow.png", "RGBA")


def disc(n=128):
    m = Image.new("L", (n, n), 0)
    ImageDraw.Draw(m).ellipse([n * 0.2, n * 0.2, n * 0.8, n * 0.8], fill=255)
    m = m.filter(ImageFilter.GaussianBlur(n * 0.1))
    img = np.zeros((n, n, 4), np.uint8)
    img[..., 3] = np.asarray(m)
    return _save(img, "disc.png", "RGBA")


MAKERS = dict(wall=wall, oak=oak, paper=paper, char=char, rshadow=rshadow, disc=disc)


def make(force=False, names=None):
    for name, fn in MAKERS.items():
        if names and name not in names:
            continue
        if force or not (PREP / f"{name}.png").exists():
            fn()


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    make("--force" in sys.argv, args or None)
    print("textures in", PREP)
