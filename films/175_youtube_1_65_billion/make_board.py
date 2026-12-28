"""The textures of this film: THE BOX OFFICE AFTER THE LAST SHOW (a cinema box-office counter at night, seen from
above). scene.py draws every object and word; this file makes the surfaces (tiled with drawImageRect, never an image
shader) and soft shadows.

Writes (once; --force redoes it) into assets/prep/:
  terrazzo.png  the counter: polished black terrazzo, cement ground with chips of white and grey marble, black stone
                and a few brass flecks (RGB, seamless both ways, 1024 px = TERRAZZO_TILE world px).
  paper.png     ticket and card stock: a fine felt-side tooth and faint fibres, near white (RGB, seamless, 1024 px);
                multiplied over the ticket colours and the cream cards.
  brass.png     brushed brass for the ticket tray, the letterboard's corners and the bell (RGB, seamless, 512 px).
  shadow.png    a soft round contact shadow (RGBA, 128 px).
  rshadow.png   a soft rounded-rect shadow (RGBA, 256 x 128).

    python3 films/175_youtube_1_65_billion/make_board.py [--force] [name ...]
"""
import pathlib
import sys

import numpy as np
from PIL import Image, ImageDraw

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

TERRAZZO_TILE = 1500.0             # world px covered by one terrazzo.png (1024 px)
PAPER_TILE = 1400.0                # world px covered by one paper.png
BRASS_TILE = 900.0                 # world px covered by one brass.png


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


def terrazzo(n=1024):
    """Black terrazzo, ground and polished: a charcoal cement ground with fine sand, then chips (irregular angular
    polygons) of white marble, grey marble, black stone and a few brass flecks; each chip has a little tone variation
    inside; a slow cloudiness and a faint polish sheen. Kept dark and calm, so cards and type above it lead."""
    rng = np.random.default_rng(7)
    S = 3                                               # draw chips at 3x, wrapped, then downsample (anti-aliased)
    N = n * S
    base = Image.new("RGB", (N, N), (40, 38, 37))
    d = ImageDraw.Draw(base)
    kinds = [((150, 146, 140), 0.10, (4, 15)), ((98, 95, 91), 0.22, (4, 14)), ((64, 62, 60), 0.32, (3, 12)),
             ((20, 20, 21), 0.28, (4, 16)), ((150, 112, 54), 0.03, (2, 5)), ((96, 62, 50), 0.04, (3, 9))]
    total = 1500
    for rgb, share, (r0, r1) in kinds:
        for _ in range(int(total * share)):
            cx, cy = rng.uniform(0, N), rng.uniform(0, N)
            r = rng.uniform(r0, r1) * S * (1.0 if rng.random() > 0.12 else 1.8)
            k = rng.integers(4, 8)
            ang = np.sort(rng.uniform(0, 2 * np.pi, k))
            rr = r * rng.uniform(0.55, 1.15, k)
            tone = rng.uniform(0.86, 1.10)
            c = tuple(int(max(0, min(255, v * tone))) for v in rgb)
            pts = [(float(cx + rr[j] * np.cos(ang[j])), float(cy + rr[j] * np.sin(ang[j]) * rng.uniform(0.7, 1.0)))
                   for j in range(k)]
            for ox in (-N, 0, N):
                for oy in (-N, 0, N):
                    if -r1 * S * 2 < cx + ox < N + r1 * S * 2 and -r1 * S * 2 < cy + oy < N + r1 * S * 2:
                        d.polygon([(x + ox, y + oy) for x, y in pts], fill=c)
    img = np.asarray(base.resize((n, n), Image.LANCZOS)).astype(np.float32)
    img = 0.72 * img + 0.28 * np.array([40, 38, 37], np.float32)          # ground and polished: calmer
    sand = pnoise(n, n, 300.0, 300.0, 11)
    cloud = pnoise(n, n, 3.0, 3.0, 12)
    mott = pnoise(n, n, 18.0, 18.0, 13)
    k = 1 + 0.035 * sand + 0.05 * cloud + 0.025 * mott
    img = img * k[..., None]
    img[..., 0] *= 1.02                                 # a warm cast (the lamps)
    img[..., 2] *= 0.97
    return _save(np.clip(img, 0, 255).astype(np.uint8), "terrazzo.png", "RGB")


def paper(n=1024):
    tooth = pnoise(n, n, 260.0, 260.0, 21)
    fib = pnoise(n, n, 90.0, 14.0, 22) * 0.5 + pnoise(n, n, 14.0, 90.0, 23) * 0.5
    cloud = pnoise(n, n, 3.0, 3.0, 24)
    base = np.array([252, 250, 246], np.float32)
    k = 1 - 0.016 * tooth + 0.010 * fib + 0.014 * cloud
    img = base * k[..., None]
    return _save(np.clip(img, 0, 255).astype(np.uint8), "paper.png", "RGB")


def brass(n=512):
    """Brushed brass: fine streaks along x, a slow sheen, a few darker spots of patina."""
    streak = pnoise(n, n, 200.0, 2.0, 31)
    sheen = pnoise(n, n, 1.5, 1.5, 32)
    pat = np.clip(pnoise(n, n, 8.0, 8.0, 33) - 1.6, 0, None)
    base = np.array([196, 152, 74], np.float32)
    k = 1 + 0.06 * streak + 0.10 * sheen - 0.20 * pat
    img = base * k[..., None]
    return _save(np.clip(img, 0, 255).astype(np.uint8), "brass.png", "RGB")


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


MAKERS = dict(terrazzo=terrazzo, paper=paper, brass=brass, shadow=shadow, rshadow=rshadow)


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
