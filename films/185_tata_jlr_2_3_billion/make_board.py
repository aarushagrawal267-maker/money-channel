"""The surfaces of this film: THE TAPE-DRAWING WALL AFTER HOURS (a car-design studio's full-size tape-drawing wall,
seen straight on at night: white drafting film, a faint blue design grid, black crepe tape for
every line and letter, racing-green and signal-red tape, graphite pencil for notes). scene.py draws the story (the
tapes, the type, the calendar, the light); this file makes the textures, all tiled with drawImageRect (never an image
shader). No maker's badge, logo or real car anywhere: the one car drawn in tape is a generic outline.

World geometry (world px; x right, y down): the grid's major lines fall every GRID world px (1 square = $1 billion).
  left column  x -4000..-600:  A hook (y 0), B what Ford paid (6000), C cash-hungry Ford (12000), D FY2025 (18000)
  right column x 1000..4400:   H lesson (0), G latest quarter (6000), F FY2026 (12000), E cyber attack (18000)

Writes (once; --force redoes it) into assets/prep/:
  film.png      drafting film: warm white, faint clouds and fibres, a few soft graphite smudges (RGB, seamless)
  crepe.png     crepe-tape crinkle (luminance, seamless, 512 px): modulates every tape strip and tape letter
  pencil.png    graphite tooth (RGBA alpha mask, seamless, 256 px): pencil type and lines
  shadow.png    a soft round contact shadow (RGBA, 128 px)
  rshadow.png   a soft rounded-rect shadow (RGBA, 256 x 128)

    python3 films/185_tata_jlr_2_3_billion/make_board.py [--force] [name ...]
"""
import pathlib
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

GRID = 1000.0                                       # world px per grid square (= $1 billion)
FILM_TILE = 3600.0                                  # world px per drafting-film tile
FILM_TEX = 1536
CREPE_W = 520.0                                     # world px per crepe tile
PENCIL_W = 380.0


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
    tmp.replace(out)                                 # atomic: render workers may call make() at once
    return out


def film():
    n = FILM_TEX
    a = pnoise(n, n, 5.0, 5.0, 11)                   # broad clouds
    b = pnoise(n, n, 36.0, 36.0, 12)                 # mottle
    c = pnoise(n, n, 260.0, 260.0, 13)               # fine tooth
    fib = pnoise(n, n, 420.0, 18.0, 14)              # faint fibres along x
    base = np.array((244, 243, 238), np.float32)
    lum = 1 + 0.012 * a + 0.008 * b + 0.010 * c + 0.006 * fib
    col = base[None, None, :] * lum[..., None]
    # soft graphite smudges: a few broad faint grey clouds where hands rested
    rng = np.random.default_rng(15)
    sm = np.zeros((n, n), np.float32)
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    for _ in range(7):
        cx, cy = rng.uniform(0, n, 2)
        rx, ry = rng.uniform(40, 140), rng.uniform(20, 70)
        for ox in (-n, 0, n):
            for oy in (-n, 0, n):
                d = ((xx - cx - ox) / rx) ** 2 + ((yy - cy - oy) / ry) ** 2
                sm += np.exp(-d) * rng.uniform(0.02, 0.05)
    col *= (1 - np.clip(sm, 0, 0.08))[..., None]
    specks = rng.random((n, n))
    col[specks > 0.99985] *= 0.75
    im = Image.fromarray(np.clip(col, 0, 255).astype(np.uint8), "RGB").filter(ImageFilter.GaussianBlur(0.5))
    return _save(np.asarray(im), "film.png", "RGB")


def crepe(n=512):
    a = pnoise(n, n, 3.0, 90.0, 21)                  # crinkles across the tape (thin in x, long in y)
    b = pnoise(n, n, 10.0, 160.0, 22)
    c = pnoise(n, n, 60.0, 60.0, 23)
    lum = np.clip(0.90 + 0.05 * a + 0.03 * b + 0.015 * c, 0.74, 1.0)
    img = (lum * 255).astype(np.uint8)
    return _save(np.stack([img] * 3, -1), "crepe.png", "RGB")


def pencil(n=256):
    a = pnoise(n, n, 120.0, 120.0, 31)
    b = pnoise(n, n, 30.0, 30.0, 32)
    alpha = np.clip(0.80 + 0.16 * a + 0.08 * b, 0.35, 1.0)
    rng = np.random.default_rng(33)
    alpha[rng.random((n, n)) > 0.985] *= 0.5
    img = np.zeros((n, n, 4), np.uint8)
    img[..., :3] = 255
    img[..., 3] = (alpha * 255).astype(np.uint8)
    return _save(img, "pencil.png", "RGBA")


def shadow(n=128):
    y, x = np.mgrid[0:n, 0:n].astype(np.float32)
    r = np.hypot(x - n / 2 + 0.5, y - n / 2 + 0.5) / (n / 2)
    a = np.clip(1 - r, 0, 1) ** 2.2
    img = np.zeros((n, n, 4), np.uint8)
    img[..., 3] = (a * 255).astype(np.uint8)
    return _save(img, "shadow.png", "RGBA")


def rshadow(w=256, h=128):
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).rounded_rectangle([w * 0.12, h * 0.2, w * 0.88, h * 0.8], radius=h * 0.1, fill=255)
    m = m.filter(ImageFilter.GaussianBlur(h * 0.12))
    img = np.zeros((h, w, 4), np.uint8)
    img[..., 3] = np.asarray(m)
    return _save(img, "rshadow.png", "RGBA")


MAKERS = dict(film=film, crepe=crepe, pencil=pencil, shadow=shadow, rshadow=rshadow)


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
