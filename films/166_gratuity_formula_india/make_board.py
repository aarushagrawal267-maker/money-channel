"""The textures of this film: THE REGISTER IN GRILLE LIGHT (a teak office table seen from above in late-afternoon sun
that falls through a wrought-iron window grille). scene.py draws the register, the payslip, the stamp, the light and
every word; this file makes the surfaces (tiled with drawImageRect, never an image shader) and a few soft sprites.

Writes (once; --force redoes it) into assets/prep/:
  teak.png     sun-faded teak (RGB, seamless, 1024 px = TEAK_W world px): long grain along x, darker growth lines that
               wander, fine pores, a soft polish cloud.
  paper.png    paper grain (L, seamless, 512 px): fibres and a soft cloud, multiplied over pages and slips.
  cloth.png    book cloth (L, seamless, 256 px): a fine plain weave, multiplied over the register's maroon binding.
  grille.png   the shadow of one bay of the window grille (L, seamless, 1024 px = GRILLE_W world px): a square frame of
               flat bars, a diamond inside it, a ring at the centre and quarter rings at the corners, blurred to a soft
               penumbra (255 = sun, low = shade). scene.py tiles it under a skew (the sun's slant) and multiplies it.
  shadow.png   a soft round contact shadow (RGBA, 128 px); rshadow.png a soft rounded-rect shadow (RGBA, 256 x 128).

    python3 films/166_gratuity_formula_india/make_board.py [--force] [name ...]
"""
import pathlib
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

TEAK_W = 2600.0                    # world px covered by one teak.png
PAPER_W = 900.0
CLOTH_W = 260.0
GRILLE_W = 4300.0                  # one grille bay's shadow, world px (before the skew)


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


def teak(n=1024):
    yy = (np.arange(n, dtype=np.float32) + 0.5)[:, None].repeat(n, 1) / n
    warp = pnoise(n, n, 3.0, 1.5, 31) * 0.035 + pnoise(n, n, 9.0, 4.0, 32) * 0.008
    # growth lines: 11 across the tile, wandering, uneven in strength
    ph = (yy + warp) * 11.0
    ring = np.abs(((ph % 1.0) - 0.5) * 2)                 # 0 at a line, 1 between lines
    line = np.clip(1 - ring / 0.40, 0, 1) ** 2.2
    lstr = 0.55 + 0.45 * (0.5 + 0.5 * np.sin(2 * np.pi * np.floor(ph) * 0.37 + 1.1))
    fine = pnoise(n, n, 300.0, 18.0, 33)                   # fibre streaks along x
    pores = pnoise(n, n, 420.0, 60.0, 34)
    cloud = pnoise(n, n, 2.5, 2.0, 35)
    band = pnoise(n, n, 40.0, 1.2, 36)                     # long colour streaks along the grain
    v = 1.0 - 0.16 * line * lstr + 0.06 * fine + 0.03 * pores + 0.05 * cloud + 0.06 * band
    base = np.array([164, 104, 56], np.float32)            # sun-faded teak
    dark = np.array([96, 54, 26], np.float32)
    k = np.clip(0.5 + 0.5 * cloud, 0, 1)[..., None] * 0.25
    img = (base * (1 - k) + dark * k) * v[..., None]
    img += np.array([16, 10, 4], np.float32) * np.clip(fine, 0, None)[..., None] * 0.6
    return _save(np.clip(img, 0, 255).astype(np.uint8), "teak.png", "RGB")


def paper(n=512):
    fib = pnoise(n, n, 180.0, 40.0, 21) * 0.5 + pnoise(n, n, 40.0, 180.0, 22) * 0.5
    cloud = pnoise(n, n, 4.0, 4.0, 23)
    speck = (np.random.default_rng(24).random((n, n)) > 0.9985).astype(np.float32)
    speck = np.asarray(Image.fromarray((speck * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8)), np.float32) / 255
    v = 236 + 7 * fib + 6 * cloud - 60 * speck
    return _save(np.clip(v, 0, 255).astype(np.uint8), "paper.png", "L")


def cloth(n=256):
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    P = 8.0
    warp = np.sin(2 * np.pi * xx / P) * 0.5 + 0.5
    weft = np.sin(2 * np.pi * yy / P) * 0.5 + 0.5
    over = ((np.floor(xx / P) + np.floor(yy / P)) % 2).astype(np.float32)
    v = 0.78 + 0.16 * (over * warp + (1 - over) * weft) + 0.05 * pnoise(n, n, 60.0, 60.0, 41) + 0.04 * pnoise(n, n, 4.0, 4.0, 42)
    return _save(np.clip(v * 255, 0, 255).astype(np.uint8), "cloth.png", "L")


def grille(n=1024):
    """One bay of the grille's shadow: flat bars (dark) on sun (white), soft-edged. Seamless (the frame bars sit on
    the tile's edges, so neighbouring bays share them)."""
    S = 3
    m = n * S
    im = Image.new("L", (m, m), 255)
    d = ImageDraw.Draw(im)
    bw = int(0.040 * m)                                    # flat bar width
    rw = int(0.026 * m)                                    # round bar / ring width
    for x0 in (0, m):                                      # the frame (half a bar on each edge -> a full bar when tiled)
        d.rectangle([x0 - bw // 2, 0, x0 + bw // 2, m], fill=0)
        d.rectangle([0, x0 - bw // 2, m, x0 + bw // 2], fill=0)
    c = m // 2
    pts = [(c, 0), (m, c), (c, m), (0, c), (c, 0)]          # the diamond
    d.line(pts, fill=0, width=rw, joint="curve")
    r = int(0.17 * m)                                      # the centre ring
    d.ellipse([c - r, c - r, c + r, c + r], outline=0, width=rw)
    r2 = int(0.055 * m)
    d.ellipse([c - r2, c - r2, c + r2, c + r2], fill=0)    # the boss at its middle
    rq = int(0.13 * m)                                     # quarter rings at the corners (full rings when tiled)
    for (cx, cy) in ((0, 0), (m, 0), (0, m), (m, m)):
        d.ellipse([cx - rq, cy - rq, cx + rq, cy + rq], outline=0, width=rw)
    im = im.resize((n, n), Image.LANCZOS)
    arr = np.asarray(im, np.float32)
    big = np.tile(arr, (3, 3))                             # blur across the edges, then cut the middle tile
    big = np.asarray(Image.fromarray(big.astype(np.uint8)).filter(ImageFilter.GaussianBlur(n * 0.016)), np.float32)
    arr = big[n:2 * n, n:2 * n]
    return _save(np.clip(arr, 0, 255).astype(np.uint8), "grille.png", "L")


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


MAKERS = dict(teak=teak, paper=paper, cloth=cloth, grille=grille, shadow=shadow, rshadow=rshadow)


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
