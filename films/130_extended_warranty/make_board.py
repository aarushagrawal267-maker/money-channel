"""The textures of this film: THE FORTUNE TELLER'S TABLE. A long table at a night fair, seen from above, under a
plum crushed-velvet cloth. scene.py draws the candles, the crystal ball, the cards, the tickets and every word; this
file makes the textures they sit on (tiled with drawImageRect, never an image shader).

Writes (once; --force redoes it) into assets/prep/:
  velvet.png  plum crushed velvet: soft sheen drifts, crushed ridges, fine pile. 1024 px = VELVET_W world px, seamless.
  stars.png   gold-thread embroidery on the cloth (RGBA): sparse small stars, crescents and seed stitches.
              2048 px = STARS_W world px, seamless (motifs that cross an edge wrap round).
  card.png    card stock fibre (alpha = mottling, drawn dark over cream card). 512 px = CARD_W world px, seamless.
  brass.png   brushed brass grain (grey, tinted in the scene). 512 px = BRASS_W world px, seamless.

    python3 films/130_extended_warranty/make_board.py [--force] [name ...]
"""
import pathlib
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

VELVET_W = 4096.0
STARS_W = 8192.0
CARD_W = 1024.0
BRASS_W = 1024.0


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


def make_velvet(n=1024):
    """Crushed velvet: the pile lies different ways in patches, so the sheen drifts in soft irregular islands with
    brighter crushed ridges between them; a fine pile grain over all. Deep plum, magenta in the sheen."""
    drift = pnoise(n, n, 2.0, 2.0, 11) * 0.75 + pnoise(n, n, 5.0, 5.0, 12) * 0.4
    ridge = np.clip(1 - np.abs(pnoise(n, n, 6.0, 6.0, 13)), 0, 1) ** 3       # crushed folds: soft broad ridges
    ridge = np.asarray(Image.fromarray((ridge * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(3)), np.float32) / 255
    pile = pnoise(n, n, 260.0, 260.0, 15) * 0.5 + pnoise(n, n, 60.0, 160.0, 16) * 0.35
    sheen = 0.42 + 0.2 * drift + 0.32 * ridge + 0.05 * pile
    sheen = np.clip(sheen, 0, 1.2)
    lo = np.array([30.0, 7.0, 27.0])
    hi = np.array([104.0, 34.0, 92.0])
    k = np.clip(sheen, 0, 1)[..., None] ** 1.35
    img = lo[None, None, :] * (1 - k) + hi[None, None, :] * k
    img += np.clip(sheen - 1.0, 0, 0.4)[..., None] * np.array([60.0, 34.0, 60.0])
    img *= (1 + 0.06 * pile[..., None])
    return _save(np.clip(img, 0, 255).astype(np.uint8), "velvet.png")


def _star(dr, x, y, r, pts, rot, fill):
    out = []
    for i in range(pts * 2):
        a = rot + i * np.pi / pts
        rr = r if i % 2 == 0 else r * 0.38
        out.append((x + rr * np.sin(a), y - rr * np.cos(a)))
    dr.polygon(out, fill=fill)


def make_stars(n=2048):
    """Gold-thread embroidery: a few small stars (4 and 5 points), crescents and seed-stitch dots, scattered thinly.
    Each motif is drawn 3x3 times (wrapped) so the tile is seamless. RGBA: thread colour + alpha."""
    img = Image.new("RGBA", (n * 3, n * 3), (0, 0, 0, 0))
    dr = ImageDraw.Draw(img)
    rng = np.random.default_rng(130)
    px = n / STARS_W                                           # tile px per world px
    motifs = []
    for _ in range(26):
        motifs.append(("star", rng.uniform(0, n), rng.uniform(0, n), rng.uniform(70, 150) * px,
                       int(rng.choice([4, 5])), rng.uniform(0, 1)))
    for _ in range(7):
        motifs.append(("moon", rng.uniform(0, n), rng.uniform(0, n), rng.uniform(90, 140) * px, 0, rng.uniform(0, 6.28)))
    for _ in range(90):
        motifs.append(("dot", rng.uniform(0, n), rng.uniform(0, n), rng.uniform(9, 16) * px, 0, 0))
    gold = (214, 170, 84, 255)
    dark = (120, 82, 30, 255)
    for kind, x, y, r, pts, rot in motifs:
        for ox in (0, n, 2 * n):
            for oy in (0, n, 2 * n):
                X, Y = x + ox, y + oy
                if kind == "star":
                    _star(dr, X + r * 0.08, Y + r * 0.1, r, pts, rot, dark)
                    _star(dr, X, Y, r, pts, rot, gold)
                elif kind == "moon":
                    dr.ellipse([X - r, Y - r, X + r, Y + r], fill=gold)
                    cx, cy = X + r * 0.45 * np.cos(rot), Y + r * 0.45 * np.sin(rot)
                    dr.ellipse([cx - r * 0.86, cy - r * 0.86, cx + r * 0.86, cy + r * 0.86], fill=(0, 0, 0, 0))
                else:
                    dr.ellipse([X - r, Y - r * 0.6, X + r, Y + r * 0.6], fill=gold)
    img = img.crop((n, n, 2 * n, 2 * n))
    a = np.asarray(img).astype(np.float32)
    # satin-stitch shading: fine diagonal thread lines brighten / darken the thread
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    lines = 0.82 + 0.3 * np.sin((xx + yy) * 2 * np.pi / 3.2)
    a[..., :3] *= lines[..., None]
    a[..., :3] = np.clip(a[..., :3], 0, 255)
    sm = np.asarray(Image.fromarray(a.astype(np.uint8), "RGBA").filter(ImageFilter.GaussianBlur(0.6)))
    return _save(sm, "stars.png", "RGBA")


def make_card(n=512):
    """Card stock: alpha = fibre mottle (drawn dark over cream card, a few percent)."""
    m = pnoise(n, n, 60.0, 60.0, 51) * 0.5 + pnoise(n, n, 8.0, 8.0, 52) * 0.6 + pnoise(n, n, 160.0, 160.0, 53) * 0.3
    a = np.clip(0.5 + 0.22 * m, 0, 1) * 64
    img = np.zeros((n, n, 4), np.uint8)
    img[..., 3] = np.clip(a, 0, 255).astype(np.uint8)
    return _save(img, "card.png", "RGBA")


def make_brass(n=512):
    """Brushed metal: long fine streaks one way, a soft cloud (grey; the scene tints it brass)."""
    streak = pnoise(n, n, 300.0, 1.5, 61) * 0.5 + pnoise(n, n, 120.0, 4.0, 62) * 0.35
    cloud = pnoise(n, n, 2.5, 2.5, 63) * 0.4
    v = 150 + 28 * streak + 22 * cloud
    img = np.repeat(np.clip(v, 0, 255)[..., None], 3, axis=2).astype(np.uint8)
    return _save(img, "brass.png")


MAKERS = {"velvet": make_velvet, "stars": make_stars, "card": make_card, "brass": make_brass}


def make(force=False, names=None):
    for name, fn in MAKERS.items():
        if names and name not in names:
            continue
        if force or not (PREP / f"{name}.png").exists():
            print("writing", fn())


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    make("--force" in sys.argv, args or None)
