"""The textures of this film: THE COURT AFTER HOURS (a school sports hall's honey-maple floor at night, seen from
above under warm high-bay lamps). scene.py draws the court paint, the dominoes' positions and falls, the pennies'
places, the light and every word; this file makes the surfaces (tiled with drawImageRect, never an image shader) and
the sprites.

Writes (once; --force redoes it) into assets/prep/:
  maple.png     honey-maple strip flooring (RGB, seamless, 1024 px = MAPLE_W world px): strips along y, each its own
                tone, fine grain streaks, butt joints at random lengths, a few darker mineral streaks.
  dom_<a><b>.png  one domino face per pip pair 0-0 .. 6-6 (RGBA, 128 x 256 = 64 x 128 world px): ivory, rounded
                corners, a centre bar with a brass spinner, black drilled pips.
  penny_<k>.png  a copper cent seen from above (RGBA, 192 px), three tones (bright, brown, tarnished): a raised rim, a
                worn field, soft relief rings. No portrait, no lettering: a generic coin.
  shadow.png    a soft round contact shadow (RGBA, 128 px); rshadow.png a soft rounded-rect shadow (RGBA, 256 x 128).

    python3 films/168_penny_doubling_30_days/make_board.py [--force] [name ...]
"""
import math
import pathlib
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

MAPLE_W = 2432.0                    # world px covered by one maple.png (16 strips of 152)
STRIP_N = 16
DOM_W, DOM_L = 64.0, 128.0          # a domino face in world px
IVORY = (244, 236, 214)
PIPS = {0: [], 1: [(0.5, 0.5)], 2: [(0.27, 0.27), (0.73, 0.73)], 3: [(0.25, 0.25), (0.5, 0.5), (0.75, 0.75)],
        4: [(0.27, 0.27), (0.73, 0.27), (0.27, 0.73), (0.73, 0.73)],
        5: [(0.25, 0.25), (0.75, 0.25), (0.5, 0.5), (0.25, 0.75), (0.75, 0.75)],
        6: [(0.27, 0.22), (0.73, 0.22), (0.27, 0.5), (0.73, 0.5), (0.27, 0.78), (0.73, 0.78)]}
PAIRS = [(a, b) for a in range(7) for b in range(a, 7)]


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


def maple(n=1024):
    sw = n // STRIP_N                                  # 64 px per strip
    rng = np.random.default_rng(1681)
    grain = pnoise(n, n, 3.0, 220.0, 11) * 0.6 + pnoise(n, n, 10.0, 600.0, 12) * 0.4     # streaks along y
    cloud = pnoise(n, n, 3.0, 3.0, 13)
    flecks = pnoise(n, n, 60.0, 400.0, 14)
    base = np.array([196, 142, 82], np.float32)        # honey maple under warm light
    img = np.zeros((n, n, 3), np.float32)
    yy = np.arange(n)
    for s in range(STRIP_N):
        x0, x1 = s * sw, (s + 1) * sw
        # each strip is made of boards of random length (wrapping round the tile), each its own tone
        cuts = np.sort(rng.uniform(0, n, int(rng.integers(1, 3))))
        tone = np.zeros(n, np.float32)
        for k in range(len(cuts)):
            a, b = cuts[k], cuts[(k + 1) % len(cuts)] + (n if k == len(cuts) - 1 else 0)
            t_ = rng.normal(0, 0.055)
            idx = (np.arange(int(a), int(b)) % n)
            tone[idx] = t_
        k_ = 1.0 + tone[:, None] + 0.07 * grain[:, x0:x1] + 0.025 * cloud[:, x0:x1]
        img[:, x0:x1] = base * k_[..., None]
        img[:, x0:x1] += np.array([10, 6, 2], np.float32) * np.clip(flecks[:, x0:x1], 0, None)[..., None] * 0.5
        # the joints: a thin dark seam at the board ends
        for c_ in cuts:
            y = int(c_) % n
            img[max(0, y - 1):y + 1, x0:x1] *= 0.62
        # the strip edges: a faint dark seam and a lighter bevel
        img[:, x0:x0 + 1] *= 0.70
        img[:, x0 + 1:x0 + 2] *= 1.04
    # a few darker mineral streaks
    for _ in range(9):
        x = int(rng.uniform(0, n))
        y0 = int(rng.uniform(0, n))
        ln = int(rng.uniform(40, 160))
        w = int(rng.uniform(2, 5))
        idx = (y0 + np.arange(ln)) % n
        fade = np.sin(np.linspace(0, math.pi, ln))[:, None, None]
        img[idx, x:x + w] *= (1 - 0.18 * fade)
    return _save(np.clip(img, 0, 255).astype(np.uint8), "maple.png", "RGB")


def domino(a, b, w=128):
    h = 2 * w
    S = 3
    W, H = w * S, h * S
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    r = int(0.16 * W)
    d.rounded_rectangle([0, 0, W - 1, H - 1], r, fill=IVORY + (255,))
    # a faint bevel: lighter top-left edge, darker bottom-right edge
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ds = ImageDraw.Draw(sh)
    ds.rounded_rectangle([0, 0, W - 1, H - 1], r, outline=(120, 100, 70, 120), width=int(0.035 * W))
    sh = sh.filter(ImageFilter.GaussianBlur(0.02 * W))
    im = Image.alpha_composite(im, sh)
    d = ImageDraw.Draw(im)
    # the centre bar and the brass spinner pin
    d.line([(0.12 * W, H / 2), (0.88 * W, H / 2)], fill=(70, 60, 50, 255), width=int(0.03 * W))
    d.ellipse([W / 2 - 0.065 * W, H / 2 - 0.065 * W, W / 2 + 0.065 * W, H / 2 + 0.065 * W], fill=(196, 150, 70, 255),
              outline=(120, 86, 30, 255), width=max(1, int(0.012 * W)))
    # pips: drilled black dots with a light lower lip
    pr = 0.085 * W
    for half, n in ((0, a), (1, b)):
        for (fx, fy) in PIPS[n]:
            cx, cy = fx * W, (half + fy) * H / 2
            if half == 1:
                cy = H / 2 + (1 - fy) * H / 2 if n in (2, 3) else cy
            d.ellipse([cx - pr, cy - pr + 0.01 * W, cx + pr, cy + pr + 0.01 * W], fill=(255, 250, 236, 200))
            d.ellipse([cx - pr, cy - pr, cx + pr, cy + pr], fill=(22, 20, 20, 255))
    im = im.resize((w, h), Image.LANCZOS)
    return _save(np.asarray(im), f"dom_{a}{b}.png", "RGBA")


def penny(k, n=192):
    S = 3
    N = n * S
    yy, xx = (np.mgrid[0:N, 0:N].astype(np.float32) + 0.5) / N - 0.5
    r = np.hypot(xx, yy) / 0.5
    tones = [((214, 130, 80), (150, 74, 40)), ((176, 104, 62), (112, 58, 32)), ((138, 92, 60), (86, 56, 38))]
    hi, lo = (np.array(c, np.float32) for c in tones[k])
    light = np.clip(0.5 - 0.9 * (xx + yy), 0, 1)        # lit from the top-left
    img = lo + (hi - lo) * light[..., None]
    rim = np.clip((r - 0.86) / 0.04, 0, 1) * np.clip((1.0 - r) / 0.03, 0, 1)
    img += 38 * rim[..., None] * (0.4 + light[..., None])
    for rr, a in ((0.80, 0.18), (0.60, 0.10), (0.38, 0.08)):
        ring = np.exp(-((r - rr) / 0.012) ** 2)
        img += 30 * a * ring[..., None] * (light[..., None] - 0.4) * 2.0
    rng = np.random.default_rng(70 + k)
    noise = pnoise(N, N, 60.0, 60.0, 71 + k)
    img *= (1 + 0.05 * noise)[..., None]
    for _ in range(12):                                   # a few scratches
        x0, y0 = rng.uniform(-0.35, 0.35, 2)
        ang = rng.uniform(0, math.pi)
        ln = rng.uniform(0.05, 0.25)
        t_ = np.clip(((xx - x0) * math.cos(ang) + (yy - y0) * math.sin(ang)) / ln, -1, 1)
        dd = np.abs(-(xx - x0) * math.sin(ang) + (yy - y0) * math.cos(ang))
        img += 18 * (np.exp(-(dd / 0.002) ** 2) * (np.abs(t_) < 1))[..., None]
    alpha = np.clip((1.0 - r) / 0.012, 0, 1) * 255
    arr = np.dstack([np.clip(img, 0, 255), alpha]).astype(np.uint8)
    im = Image.fromarray(arr, "RGBA").resize((n, n), Image.LANCZOS)
    return _save(np.asarray(im), f"penny_{k}.png", "RGBA")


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


MAKERS = dict(maple=maple, shadow=shadow, rshadow=rshadow)
for _a, _b in PAIRS:
    MAKERS[f"dom_{_a}{_b}"] = (lambda a=_a, b=_b: domino(a, b))
for _k in range(3):
    MAKERS[f"penny_{_k}"] = (lambda k=_k: penny(k))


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
