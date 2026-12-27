"""The textures of this film: THE SLUICE AT FIRST LIGHT (a prospector's riverbed seen from above at dawn).
scene.py draws the planks' paint, gold leaf, pans, posts, tags, light and every word; this file makes the surfaces
(tiled with drawImageRect, never an image shader), the sluice's pebble fills and a few soft sprites.

Writes (once; --force redoes it) into assets/prep/:
  gravel.png   the riverbed (RGB, seamless): wet river pebbles, slate blue-grey with ochre and quartz, lit from the
               upper left, wet highlights, dark silt between. 1024 px = GRAVEL_W world px.
  timber.png   weathered pine (RGB, seamless): silvered grain along x, a few checks and knots. 1024 x 512 px.
  caustic.png  thin-water caustics (L, seamless, 512 px): a faint moving shimmer over the gravel.
  sl0..sl3.png the sluice fill: 84 columns x 302 rows + 48 = 25,332 pebbles, one per company, in the order of the
               data file (best first), CELL_PX image px per pebble.
                 sl0 every pebble natural; sl1 the 14,663 that did worse than T-bills sunk dark (the rest as sl0);
                 sl2 = sl1 + the top 1,092 (rows 0-12) as gold nuggets; sl3 = gold rows + every other pebble one
                 flat wet grey ("all together = T-bills").
  shadow.png   a soft round contact shadow (RGBA, 128 px); rshadow.png a soft rounded-rect shadow (RGBA, 256 x 128).

    python3 films/164_bessembinder_4_percent_stocks/make_board.py [--force] [name ...]
"""
import math
import pathlib
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

PREP = HERE / "assets" / "prep"

GRAVEL_W = 2600.0                  # world px covered by one gravel.png
TIMBER_W = 2400.0                  # world px covered by one timber.png (width)
CAUSTIC_W = 1900.0
SCOLS = 84                         # 84 x 13 = 1,092: the top 4% fills the first thirteen rows
SROWS = -(-F.N_COMPANIES // SCOLS)
SLAST = F.N_COMPANIES - SCOLS * (SROWS - 1)
TOP_ROWS = F.TOP_N // SCOLS
CELL_PX = 12
assert SCOLS * TOP_ROWS == F.TOP_N and (SROWS, SLAST) == (302, 48)
assert SCOLS * (SROWS - 1) + SLAST == F.N_COMPANIES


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


ROCKS = np.array([(92, 104, 116), (74, 84, 96), (110, 118, 124), (64, 70, 78), (122, 108, 88), (98, 86, 70),
                  (138, 132, 122), (84, 92, 88), (146, 112, 82), (170, 166, 156), (56, 62, 70), (104, 96, 90)],
                 np.float32)
LIGHT = np.array([-0.48, -0.58, 0.66], np.float32)
LIGHT /= np.linalg.norm(LIGHT)


def _shade(hgt, colr, gap_rgb, spec=0.55, rough=None, amb=0.42):
    gy, gx = np.gradient(hgt)
    nz = np.ones_like(hgt)
    nrm = np.stack([-gx, -gy, nz], -1)
    nrm /= np.linalg.norm(nrm, axis=-1, keepdims=True)
    lam = np.clip((nrm * LIGHT).sum(-1), 0, 1)
    half = LIGHT + np.array([0, 0, 1], np.float32)
    half /= np.linalg.norm(half)
    sp = np.clip((nrm * half).sum(-1), 0, 1) ** 38
    k = amb + (1 - amb) * lam
    if rough is not None:
        k = k * (1 + 0.08 * rough)
    img = colr * k[..., None] + 255 * spec * sp[..., None]
    mask = (hgt > 0).astype(np.float32)
    img = img * mask[..., None] + np.array(gap_rgb, np.float32) * (1 - mask[..., None])
    return img


def gravel(n=1024):
    rng = np.random.default_rng(164)
    hgt = np.zeros((n, n), np.float32)
    colr = np.zeros((n, n, 3), np.float32)
    pts = []
    for i in range(5200):
        r = float(np.clip(rng.lognormal(math.log(15), 0.45), 6, 52))
        x, y = rng.uniform(0, n), rng.uniform(0, n)
        ok = True
        for (px, py, pr) in pts[-400:]:
            dx = (x - px + n / 2) % n - n / 2
            dy = (y - py + n / 2) % n - n / 2
            if dx * dx + dy * dy < (0.62 * (r + pr)) ** 2:
                ok = False
                break
        if ok:
            pts.append((x, y, r))
    for (x, y, r) in pts:
        a = rng.uniform(0, math.pi)
        e = rng.uniform(0.62, 1.0)
        R = int(r + 2)
        ys = np.arange(int(y) - R, int(y) + R + 1)
        xs = np.arange(int(x) - R, int(x) + R + 1)
        yy, xx = np.meshgrid(ys, xs, indexing="ij")
        dx, dy = xx - x, yy - y
        u = (dx * math.cos(a) + dy * math.sin(a)) / r
        v = (-dx * math.sin(a) + dy * math.cos(a)) / (r * e)
        d2 = u * u + v * v
        h = np.where(d2 < 1, np.sqrt(np.clip(1 - d2, 0, 1)) * r * 0.55, 0).astype(np.float32)
        yi, xi = yy % n, xx % n
        cur = hgt[yi, xi]
        win = h > cur
        base = ROCKS[rng.integers(0, len(ROCKS))] * rng.uniform(0.85, 1.12)
        hgt[yi[win], xi[win]] = h[win]
        colr[yi[win], xi[win]] = base
    rough = pnoise(n, n, 300, 300, 5)
    img = _shade(hgt, colr, (24, 28, 32), spec=0.42, rough=rough)
    big = pnoise(n, n, 3, 3, 7)
    img *= (1 + 0.07 * big)[..., None]
    img = img * np.array([0.92, 0.97, 1.05], np.float32)      # cold dawn light, wet
    return _save(np.clip(img, 0, 255).astype(np.uint8), "gravel.png", "RGB")


def timber(w=1024, h=512):
    rng = np.random.default_rng(64)
    grain = pnoise(h, w, 90.0, 2.2, 11) * 0.6 + pnoise(h, w, 260.0, 6.0, 12) * 0.4
    fine = pnoise(h, w, 420.0, 30.0, 13)
    wave = pnoise(h, w, 4.0, 1.5, 14)
    yy = np.arange(h, dtype=np.float32)[:, None] + 18 * wave
    rings = (np.sin(yy * 2 * math.pi / 7.0 + 3.0 * grain) * 0.5 + 0.5) ** 3
    rings2 = (np.sin(yy * 2 * math.pi / 2.6 + 5.0 * fine) * 0.5 + 0.5) ** 4
    v = 0.76 + 0.07 * grain + 0.04 * fine - 0.13 * rings - 0.05 * rings2
    base = np.array([150, 136, 118], np.float32)              # silvered pine
    img = base[None, None, :] * v[..., None]
    warm = pnoise(h, w, 2.0, 2.0, 15)
    img += np.stack([6 * warm, 3 * warm, -3 * warm], -1)
    im = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(im)
    for i in range(16):                                        # checks (drying cracks) along the grain
        x, y = rng.uniform(0, w), rng.uniform(0, h)
        L = rng.uniform(40, 220)
        for ox in (-w, 0, w):
            d.line([(x + ox, y), (x + ox + L, y + rng.normal(0, 2))], fill=255, width=int(rng.integers(1, 3)))
    ck = np.asarray(im.filter(ImageFilter.GaussianBlur(0.7)), np.float32) / 255
    img *= (1 - 0.45 * ck)[..., None]
    for i in range(2):                                         # knots
        kx, ky = rng.uniform(0, w), rng.uniform(0, h)
        yy2, xx2 = np.mgrid[0:h, 0:w].astype(np.float32)
        dx = (xx2 - kx + w / 2) % w - w / 2
        dy = (yy2 - ky + h / 2) % h - h / 2
        r = np.hypot(dx / 2.2, dy)
        img *= (1 - 0.35 * np.exp(-(r / 9.0) ** 2) - 0.08 * np.exp(-(r / 22.0) ** 2) * (np.sin(r) * 0.5 + 0.5))[..., None]
    return _save(np.clip(img, 0, 255).astype(np.uint8), "timber.png", "RGB")


def caustic(n=512):
    a = pnoise(n, n, 9.0, 9.0, 21)
    b = pnoise(n, n, 13.0, 13.0, 22)
    c = np.abs(np.sin(2.6 * a) * np.cos(2.2 * b))
    c = np.clip((c - 0.55) / 0.45, 0, 1) ** 1.6
    c = np.asarray(Image.fromarray((c * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2)), np.float32)
    return _save(np.clip(c, 0, 255).astype(np.uint8), "caustic.png", "L")


def _sluice_layers():
    """Height and colour per pixel for every cell, and the per-cell index map."""
    rng = np.random.default_rng(2016)
    C = CELL_PX
    W, H = SCOLS * C, SROWS * C
    yy, xx = np.mgrid[0:C, 0:C].astype(np.float32) + 0.5
    idx = np.full((H, W), -1, np.int32)
    hgt = np.zeros((H, W), np.float32)
    nat = np.zeros((H, W, 3), np.float32)
    for k in range(F.N_COMPANIES):
        r_, c_ = divmod(k, SCOLS)
        cx, cy = C / 2 + rng.normal(0, 0.5), C / 2 + rng.normal(0, 0.5)
        rx, ry = rng.uniform(0.45, 0.53) * C, rng.uniform(0.40, 0.50) * C
        a = rng.uniform(0, math.pi)
        dx, dy = xx - cx, yy - cy
        u = (dx * math.cos(a) + dy * math.sin(a)) / rx
        v = (-dx * math.sin(a) + dy * math.cos(a)) / ry
        d2 = u * u + v * v
        h = np.where(d2 < 1, np.sqrt(np.clip(1 - d2, 0, 1)) * 3.2, 0)
        sl = (slice(r_ * C, r_ * C + C), slice(c_ * C, c_ * C + C))
        hgt[sl] = h
        idx[sl] = np.where(h > 0, k, -1)
        nat[sl] = ROCKS[rng.integers(0, len(ROCKS))] * rng.uniform(1.25, 1.6)
    return W, H, idx, hgt, nat


def sluice():
    W, H, idx, hgt, nat = _sluice_layers()
    gap = (30, 34, 38)
    rough = pnoise(H, W, H / 3.0, W / 3.0, 31) if False else None
    neg = idx >= F.N_POSITIVE                                  # the data file's order: positives first
    top = (idx >= 0) & (idx < F.TOP_N)
    s0 = _shade(hgt, nat * 1.05, gap, spec=0.38)
    dark = nat * np.array([0.26, 0.17, 0.15], np.float32) + np.array([34, 12, 6], np.float32)
    c1 = np.where(neg[..., None], dark, nat * 1.05)
    s1 = _shade(hgt, c1, gap, spec=0.22)
    rng = np.random.default_rng(7)
    gold = np.array([236, 178, 52], np.float32)
    gv = (0.88 + 0.22 * rng.random(F.TOP_N)).astype(np.float32)
    gmul = np.where(top, gv[np.clip(idx, 0, F.TOP_N - 1)], 1.0)
    c2 = np.where(top[..., None], gold[None, None, :] * gmul[..., None], c1)
    s2 = _shade(hgt * np.where(top, 1.35, 1.0), c2, gap, spec=0.34)
    s2 = np.where(top[..., None], _shade(hgt * 1.35, c2, gap, spec=0.95, amb=0.5), s2)
    flat = np.array([132, 142, 152], np.float32)
    c3 = np.where(top[..., None], c2, flat[None, None, :])
    s3 = _shade(hgt, c3, gap, spec=0.2)
    s3 = np.where(top[..., None], s2, s3)
    for k, s in enumerate((s0, s1, s2, s3)):
        a = np.full((H, W), 255, np.uint8)
        arr = np.dstack([np.clip(s, 0, 255).astype(np.uint8), a])
        if SLAST < SCOLS:                                       # the last row is partial: transparent beyond it
            arr[(SROWS - 1) * CELL_PX:, SLAST * CELL_PX:, :] = 0
        _save(arr, f"sl{k}.png", "RGBA")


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


MAKERS = dict(gravel=gravel, timber=timber, caustic=caustic, sl3=sluice, shadow=shadow, rshadow=rshadow)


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
