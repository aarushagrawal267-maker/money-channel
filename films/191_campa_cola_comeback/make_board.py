"""The surfaces of this film: THE CARROM BOARD AT NIGHT (a big carrom board seen from straight above under one
hanging bulb). scene.py draws the board's frame, markings, pockets, coins, printed type, slips and props; this file
makes the textures, all tiled with drawImageRect (never an image shader). Nothing here carries a word, a logo or a
brand.

World geometry (world px; x right, y down): the playing surface runs -S .. +S on both axes (S = 8000), the frame
FRAME wide around it; a cotton dhurrie on the floor outside.

Writes (once; --force redoes it) into assets/prep/:
  ply.png      the playing surface: pale birch plywood veneer under old lacquer, seamless (PLY_TILE world px), RGB.
  powder.png   boric powder dusted on the board: white specks and soft drifts, RGBA, seamless.
  rosewood.png the frame: dark polished rosewood with long grain along x, seamless, RGB.
  dhurrie.png  a flat-woven cotton floor rug: faded ochre, rust, charcoal and cream stripes along y, seamless, RGB.
  paper.png    cream score-pad paper (grey fibre, multiplied over the slip's colour), seamless.
  rshadow.png  a soft rounded-rect contact shadow (RGBA).

    python3 films/191_campa_cola_comeback/make_board.py [--force] [name ...]
"""
import pathlib
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

S = 8000.0                                 # half the playing surface
FRAME = 900.0                              # the rosewood frame's width
PLY_TILE = 5400.0                          # world px per plywood tile
PLY_TEX = 2048
POWDER_TILE = 2600.0
WOOD_TILE = 3600.0
RUG_TILE = 4200.0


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


def ply():
    n = PLY_TEX
    base = np.array((234, 216, 180), np.float32)          # pale birch
    img = np.ones((n, n, 3), np.float32) * base
    # veneer grain: long soft streaks along x, with a slow wander (rotary-cut birch)
    wander = pnoise(n, n, 3, 2, 1) * 18
    y = np.mgrid[0:n, 0:n][0].astype(np.float32)
    g1 = np.sin(2 * np.pi * (y + wander) / n * 90 + 1.5 * pnoise(n, n, 6, 1.5, 2))
    g2 = pnoise(n, n, 700, 10, 3)
    g3 = pnoise(n, n, 160, 3, 4)
    img *= (1 - 0.010 * g1 - 0.014 * g2 - 0.010 * g3)[..., None]
    # figure and lacquer: slow warm mottling, a little honey in the low spots
    mot = pnoise(n, n, 4, 4, 5)
    img *= (1 + 0.025 * mot)[..., None]
    img += np.array((3, 0, -6), np.float32) * np.clip(pnoise(n, n, 5, 3, 6), 0, None)[..., None]
    # tiny dark flecks (pores) and pale scuffs where fingers and coins wore the lacquer
    fl = np.clip(pnoise(n, n, 600, 600, 7) - 3.0, 0, 1)
    img *= (1 - 0.18 * fl)[..., None]
    sc = np.clip(pnoise(n, n, 40, 12, 8) - 1.8, 0, 1) * 0.5
    img = img * (1 - 0.12 * sc[..., None]) + np.array((248, 236, 208), np.float32) * 0.12 * sc[..., None]
    return _save(np.clip(img, 0, 255).astype(np.uint8), "ply.png", "RGB")


def powder(n=1024):
    """Boric powder: fine white specks everywhere, denser soft drifts in places (alpha = powder)."""
    rng = np.random.default_rng(31)
    fine = np.clip(pnoise(n, n, 500, 500, 32) - 1.9, 0, 1)
    drift = np.clip(pnoise(n, n, 5, 5, 33) * 0.6 + 0.15, 0, 1)
    a = fine * (0.5 + 0.9 * drift) + 0.06 * drift * np.clip(pnoise(n, n, 60, 60, 34) + 0.5, 0, 1)
    sp = Image.new("L", (n, n), 0)
    d = ImageDraw.Draw(sp)
    for _ in range(1600):
        x, yy = rng.uniform(0, n), rng.uniform(0, n)
        r = rng.uniform(0.6, 1.8)
        v = int(rng.uniform(90, 230))
        for dx in (-n, 0, n):
            for dy in (-n, 0, n):
                d.ellipse([x + dx - r, yy + dy - r, x + dx + r, yy + dy + r], fill=v)
    a = np.clip(a * 0.55 + np.asarray(sp, np.float32) / 255 * 0.8, 0, 1)
    img = np.zeros((n, n, 4), np.uint8)
    img[..., :3] = 250
    img[..., 3] = (a * 255).astype(np.uint8)
    return _save(img, "powder.png", "RGBA")


def rosewood(n=1024):
    y = np.mgrid[0:n, 0:n][0].astype(np.float32)
    base = np.array((78, 38, 24), np.float32)
    img = np.ones((n, n, 3), np.float32) * base
    wander = pnoise(n, n, 3, 1.5, 40) * 26
    g = np.sin(2 * np.pi * (y + wander) / n * 46 + 2.0 * pnoise(n, n, 8, 1.2, 41))
    img *= (1 + 0.16 * g + 0.10 * pnoise(n, n, 300, 6, 42) + 0.08 * pnoise(n, n, 40, 2, 43))[..., None]
    dark = np.clip(pnoise(n, n, 20, 1.6, 44) - 0.8, 0, None)
    img *= (1 - 0.25 * dark)[..., None]
    img += np.array((10, 2, -2), np.float32) * np.clip(pnoise(n, n, 6, 3, 45), 0, None)[..., None]
    return _save(np.clip(img, 0, 255).astype(np.uint8), "rosewood.png", "RGB")


def dhurrie(n=1024):
    """Flat-woven cotton: stripes along y (faded ochre, rust, charcoal, cream), a fine over-under weave, soft wear."""
    x = np.mgrid[0:n, 0:n][1].astype(np.float32)
    y = np.mgrid[0:n, 0:n][0].astype(np.float32)
    bands = [(0.00, (176, 124, 52)), (0.30, (70, 62, 56)), (0.33, (214, 200, 170)), (0.37, (70, 62, 56)),
             (0.40, (150, 74, 44)), (0.62, (70, 62, 56)), (0.65, (214, 200, 170)), (0.69, (70, 62, 56)),
             (0.72, (176, 124, 52))]
    u = x / n
    img = np.zeros((n, n, 3), np.float32)
    for i, (p, c) in enumerate(bands):
        q = bands[i + 1][0] if i + 1 < len(bands) else 1.0
        m = (u >= p) & (u < q)
        img[m] = c
    weave = np.sin(2 * np.pi * x / 6.0) * np.sin(2 * np.pi * y / 6.0)
    img *= (1 + 0.07 * weave + 0.05 * pnoise(n, n, 200, 200, 50))[..., None]
    img *= (1 + 0.08 * pnoise(n, n, 5, 5, 51))[..., None]
    img = img * 0.82 + np.array((120, 116, 108), np.float32) * 0.18      # faded by washing
    return _save(np.clip(img, 0, 255).astype(np.uint8), "dhurrie.png", "RGB")


def paper(n=512):
    fib = pnoise(n, n, 260, 260, 60)
    a = 0.965 + 0.02 * fib + 0.012 * pnoise(n, n, 20, 20, 61)
    dots = np.clip(pnoise(n, n, 200, 200, 62) - 2.9, 0, 1)
    a *= 1 - 0.2 * dots
    return _save(np.stack([(np.clip(a, 0, 1) * 255).astype(np.uint8)] * 3, -1), "paper.png", "RGB")


def rshadow(w=256, h=128):
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).rounded_rectangle([w * 0.12, h * 0.2, w * 0.88, h * 0.8], radius=h * 0.1, fill=255)
    m = m.filter(ImageFilter.GaussianBlur(h * 0.12))
    img = np.zeros((h, w, 4), np.uint8)
    img[..., 3] = np.asarray(m)
    return _save(img, "rshadow.png", "RGBA")


MAKERS = dict(ply=ply, powder=powder, rosewood=rosewood, dhurrie=dhurrie, paper=paper, rshadow=rshadow)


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
