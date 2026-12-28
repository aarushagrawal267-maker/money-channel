"""The textures of this film: THE BINDERY (a bookbinder's bench at night, seen from above; the whole ground is one
huge sheet of indigo marbled endpaper). scene.py draws the book-cloth boards, the books, the slips, the foil and every
word; this file makes the surfaces (tiled with drawImageRect, never an image shader) and the soft shadows.

Writes (once; --force redoes it) into assets/prep/:
  marble.png    the ground: swirled marbling, indigo bands curled by a stylus, thin cream veins and threads of
                saffron, teal and oxblood (RGB, seamless both ways, 2048 px = MARBLE_TILE world px).
  cloth.png     book cloth (buckram): a fine linen weave, grey around 200 (RGB, seamless, 512 px = CLOTH_TILE world px),
                multiplied over a board's colour.
  paper.png     cream laid paper for the slips (RGB, seamless, 1024 px = PAPER_TILE world px).
  shadow.png    a soft round contact shadow (RGBA, 128 px).
  rshadow.png   a soft rounded-rect shadow (RGBA, 256 x 128).

    python3 films/173_flipkart_walmart_1_lakh_crore/make_board.py [--force] [name ...]
"""
import pathlib
import sys

import numpy as np
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

MARBLE_TILE = 6400.0                # world px covered by one marble.png (2048 px)
CLOTH_TILE = 360.0                  # world px covered by one cloth.png (512 px)
PAPER_TILE = 1400.0                 # world px covered by one paper.png (1024 px)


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


def marble(n=2048):
    """Swirled marbling (ebru): bands of floated colour, drawn across the bath and then pushed around by a slow stylus
    swirl, so they curl into eyes and tongues; mostly indigo, with thin cream veins and threads of saffron, teal and
    oxblood. Seamless both ways (integer band count, periodic flow)."""
    yy, xx = (np.mgrid[0:n, 0:n].astype(np.float32) + 0.5) / n
    w1 = pnoise(n, n, 2.2, 2.2, 1) * 0.11 + pnoise(n, n, 5.5, 5.5, 2) * 0.035 + pnoise(n, n, 13, 13, 3) * 0.008
    w2 = pnoise(n, n, 2.2, 2.2, 4) * 0.11 + pnoise(n, n, 5.5, 5.5, 5) * 0.035
    u = xx + w1
    v = yy + w2
    phase = 7 * u + 2.0 * np.sin(2 * np.pi * 3 * v) + 0.03 * np.sin(2 * np.pi * 26 * v)
    f = phase % 1.0
    bands = [(0.00, (20, 24, 54)), (0.30, (27, 34, 76)), (0.44, (34, 44, 92)), (0.495, (132, 120, 94)),
             (0.525, (110, 76, 34)), (0.58, (30, 39, 82)), (0.70, (23, 50, 62)), (0.78, (22, 28, 62)),
             (0.85, (80, 32, 36)), (0.89, (19, 23, 52)), (1.00, (20, 24, 54))]
    pos = np.array([b[0] for b in bands])
    cols = np.array([b[1] for b in bands], np.float32)
    img = np.stack([np.interp(f, pos, cols[:, k]) for k in range(3)], -1)
    mott = pnoise(n, n, 120, 120, 7)                    # the pigment's fine mottle
    cloud = pnoise(n, n, 2.0, 2.0, 8)                   # and a slow unevenness of the bath
    img *= (1 + 0.05 * mott + 0.07 * cloud)[..., None]
    return _save(np.clip(img, 0, 255).astype(np.uint8), "marble.png", "RGB")


def cloth(n=512):
    """Linen-weave book cloth, grey ~200: warp and weft threads with irregular thickness, fuzz and slubs."""
    rng = np.random.default_rng(7)
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    k = 128                                             # threads across the tile each way (periodic)
    tx = np.sin(2 * np.pi * xx * k / n) * 0.5 + 0.5
    ty = np.sin(2 * np.pi * yy * k / n) * 0.5 + 0.5
    over = (np.floor(xx * k / n) + np.floor(yy * k / n)) % 2
    thick_x = 1 + 0.25 * pnoise(n, n, 1.0, 64.0, 1)
    thick_y = 1 + 0.25 * pnoise(n, n, 64.0, 1.0, 2)
    wv = np.where(over > 0, tx ** (0.8 * thick_x), ty ** (0.8 * thick_y))
    fuzz = pnoise(n, n, 60.0, 60.0, 3)
    slub = pnoise(n, n, 2.0, 30.0, 4) * 0.5 + pnoise(n, n, 30.0, 2.0, 5) * 0.5
    g = 168 + 50 * wv + 7 * fuzz + 9 * slub
    img = np.repeat(g[..., None], 3, axis=2)
    return _save(np.clip(img, 0, 255).astype(np.uint8), "cloth.png", "RGB")


def paper(n=1024):
    """Cream laid paper: faint laid lines, chain lines, fibres."""
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    laid = 0.5 + 0.5 * np.sin(2 * np.pi * yy * 96 / n)
    chain = np.exp(-(((xx % (n / 8)) - n / 16) / 3.0) ** 2)
    fib = pnoise(n, n, 80.0, 18.0, 41) * 0.6 + pnoise(n, n, 18.0, 80.0, 42) * 0.4
    cloud = pnoise(n, n, 4.0, 4.0, 43)
    base = np.array([236, 226, 202], np.float32)
    k = 1 - 0.018 * laid - 0.025 * chain + 0.012 * fib + 0.025 * cloud
    img = base * k[..., None]
    return _save(np.clip(img, 0, 255).astype(np.uint8), "paper.png", "RGB")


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


MAKERS = dict(marble=marble, cloth=cloth, paper=paper, shadow=shadow, rshadow=rshadow)


def make(force=False, names=None):
    for k, fn in MAKERS.items():
        if names and k not in names:
            continue
        if force or not (PREP / f"{k}.png").exists():
            fn()


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    make(force="--force" in sys.argv, names=args or None)
    print("made:", len(list(PREP.glob("*.png"))), "files")
