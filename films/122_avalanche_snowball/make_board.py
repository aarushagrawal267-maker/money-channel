"""The textures of this film: THE GOODS LINE AT DAWN. Two railway lines seen side on, one above the other: the upper
line runs along the top of a Victorian retaining wall of blue engineering brick (English bond, stone coping), the
lower line at its foot. scene.py draws the sky, the trains, the wagons' coal, the mileposts and the signs; this file
makes the seamless textures they are painted with.

Writes (once; --force redoes it) into assets/prep/:
  brick.png   blue engineering brick, English bond, soot and efflorescence; 2240 x 2250 px = 4480 x 4500 world px
  stone.png   dressed sandstone coping blocks (a strip), 2048 x 160 px = 4096 x 320 world px
  ballast.png side view of a ballast shoulder (stones, alpha at the lumpy top), 2048 x 256 px = 4096 x 512 world px
  plank.png   wagon side planks painted goods-wagon bauxite, worn to timber, 1024 x 1024 px = 1024 x 1024 world px
  coal.png    a heap face of coal lumps with glints (seamless), 1024 px
  embers.png  burning embers: charred lumps over orange-red glow (seamless), 1024 px
  chips.png   enamel chips and scratches (alpha = wear), 512 px
  smoke.png   one soft puff of smoke (alpha), 256 px

    python3 films/122_avalanche_snowball/make_board.py [--force] [name ...]
"""
import pathlib
import sys

import numpy as np
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

BRICK_W, BRICK_H = 4480.0, 4500.0     # world px of one brick tile
STRETCH = 280.0                       # world px per stretcher (incl. joint)
COURSE = 93.75                        # world px per course (incl. joint)
K = 0.5                               # image px per world px in brick.png


def pnoise(h, w, sy, sx, seed):
    """Periodic (tileable) noise, unit std: sy / sx = cut-off in cycles across the tile (anisotropic)."""
    rng = np.random.default_rng(seed)
    n = rng.standard_normal((h, w))
    fy = np.fft.fftfreq(h)[:, None] * h / sy
    fx = np.fft.fftfreq(w)[None, :] * w / sx
    out = np.real(np.fft.ifft2(np.fft.fft2(n) * np.exp(-(fx ** 2 + fy ** 2))))
    return ((out - out.mean()) / (out.std() + 1e-9)).astype(np.float32)


def blur(a, r):
    h, w = a.shape[:2]
    fy, fx = np.fft.fftfreq(h)[:, None], np.fft.fftfreq(w)[None, :]
    g = np.exp(-2 * (np.pi * r) ** 2 * (fx ** 2 + fy ** 2))
    if a.ndim == 3:
        return np.stack([np.real(np.fft.ifft2(np.fft.fft2(a[..., i]) * g)) for i in range(a.shape[2])], -1).astype(np.float32)
    return np.real(np.fft.ifft2(np.fft.fft2(a) * g)).astype(np.float32)


def _save(img, name, mode="RGB"):
    PREP.mkdir(parents=True, exist_ok=True)
    out = PREP / name
    tmp = out.with_suffix(".tmp.png")
    Image.fromarray(img, mode).save(tmp)
    tmp.replace(out)                                   # atomic: render workers may call make() at once
    return out


def make_brick():
    W, H = int(BRICK_W * K), int(BRICK_H * K)          # 2240 x 2250
    sw, ch = STRETCH * K, COURSE * K                    # 140, 46.875 image px
    joint = 6.0 * K * 2                                 # 6 image px of mortar
    rng = np.random.default_rng(122)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    course = np.floor(yy / ch).astype(np.int32)
    v = (yy - course * ch)                              # px into the course from its top
    header = (course % 2 == 1)                          # English bond: headers on odd courses
    pitch = np.where(header, sw / 2, sw)
    off = np.where(header, sw / 4, 0.0)
    xs = (xx + off) % W
    col = np.floor(xs / pitch).astype(np.int32)
    u = xs - col * pitch                                # px into the brick from its left
    ncourse = int(round(H / ch))
    ids = (course % ncourse) * 64 + (col % 64)
    # per-brick colour: blue-black engineering brick, some purple, some slate, a few brownish
    nb = ncourse * 64
    base = np.array([[44, 46, 58], [52, 46, 60], [36, 42, 56], [30, 32, 40], [58, 48, 46], [46, 50, 62]], np.float32)
    pick = rng.choice(len(base), nb, p=[0.28, 0.2, 0.2, 0.2, 0.05, 0.07])
    tone = rng.uniform(0.82, 1.16, nb)
    bcol = base[pick] * tone[:, None]
    img = bcol[ids]
    # inside each brick: fire-flash mottling, a sheen toward the top-left, a darker lower edge
    mott = pnoise(H, W, 30, 30, 3) * 0.6 + pnoise(H, W, 90, 90, 4) * 0.4
    img *= (1 + 0.09 * mott[..., None])
    bw = np.where(header, sw / 2, sw)
    fu = np.clip(u / bw, 0, 1)
    fv = np.clip(v / ch, 0, 1)
    sheen = np.exp(-((fv - 0.22) / 0.2) ** 2) * (0.6 + 0.4 * np.cos((fu - 0.3) * 2.2))
    img += (sheen * 14)[..., None] * np.array([0.9, 0.95, 1.15], np.float32)
    img *= (1 - 0.22 * np.clip((fv - 0.7) / 0.3, 0, 1) ** 2)[..., None]
    # arrises: a lit top edge and a dark shadow under each brick
    in_brick = (u > joint) & (v > joint)
    mortar = ~in_brick
    mcol = np.array([64, 64, 68], np.float32) * (1 + 0.12 * pnoise(H, W, 200, 200, 5)[..., None])
    img = np.where(mortar[..., None], mcol, img)
    top_lip = np.exp(-((v - joint - 1.0) / 1.2) ** 2) * in_brick
    img += (top_lip * 16)[..., None]
    shadow = np.exp(-(np.maximum(0, v - 0.0) / 2.5)) * mortar * (v < joint + 0.5)
    img *= (1 - 0.45 * shadow)[..., None]
    # chips on a few arrises
    chipf = np.clip((pnoise(H, W, 260, 260, 6) - 2.1) / 0.3, 0, 1) * (np.minimum(u, v) < joint + 5)
    img = img * (1 - 0.5 * chipf[..., None]) + mcol * (0.5 * chipf[..., None])
    # soot: long vertical streaks and a general darkening that wanders
    soot = blur(np.clip(pnoise(H, W, 1.5, 120, 7), 0, None), 1.0)
    img *= (1 - 0.18 * np.clip(soot, 0, 2.5))[..., None]
    img *= (1 + 0.10 * pnoise(H, W, 2.5, 3, 8))[..., None]
    # efflorescence: faint white runs under some joints
    eff = np.clip(pnoise(H, W, 3, 60, 9) - 1.4, 0, None) * np.clip(pnoise(H, W, 40, 40, 10), 0, None)
    img += (np.clip(eff, 0, 1.5) * 22)[..., None]
    img += pnoise(H, W, 600, 600, 11)[..., None] * 2.2
    return _save(img.clip(0, 255).astype(np.uint8), "brick.png")


def make_stone(w=2048, h=160):
    """Coping blocks: buff sandstone darkened by soot, joints every ~300 world px, a weathered top arris."""
    rng = np.random.default_rng(31)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    blk = 150.0
    j = (xx % blk)
    idx = (xx // blk).astype(np.int32)
    tone = rng.uniform(0.78, 1.08, int(w / blk) + 2)[idx]
    base = np.array([128, 118, 100], np.float32)
    n = pnoise(h, w, 40, 120, 32) * 0.5 + pnoise(h, w, 8, 30, 33) * 0.5
    img = base * tone[..., None] * (1 + 0.12 * n[..., None])
    img *= (0.62 + 0.38 * np.clip(1 - yy / h, 0, 1) ** 0.6)[..., None]          # soot heavier lower down
    img *= (1 - 0.6 * np.exp(-(np.minimum(j, blk - j)) / 1.6))[..., None]      # joints
    img += (np.exp(-((yy - 5) / 3.0) ** 2) * 26)[..., None]                    # lit top arris
    img *= (1 - 0.55 * np.clip((yy - h * 0.84) / (h * 0.16), 0, 1))[..., None] # drip edge shadow
    return _save(img.clip(0, 255).astype(np.uint8), "stone.png")


def make_ballast(w=2048, h=256):
    """Side view of a ballast shoulder: angular grey stones, a lumpy top edge (alpha), darker toward the bottom."""
    rng = np.random.default_rng(41)
    img = np.zeros((h, w, 3), np.float32)
    a = np.zeros((h, w), np.float32)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    # stones as jittered Voronoi-ish blobs: draw many small ellipses
    n = 2600
    cx = rng.uniform(0, w, n); cy = rng.uniform(10, h, n) ** 1.0
    rr = rng.uniform(5, 11, n)
    shade = rng.uniform(0.6, 1.15, n)
    base = np.array([118, 114, 108], np.float32)
    order = np.argsort(cy)
    for i in order:
        x0, y0, r = cx[i], cy[i], rr[i]
        xa, xb = int(x0 - r - 2), int(x0 + r + 3)
        ya, yb = max(0, int(y0 - r - 2)), min(h, int(y0 + r + 3))
        if yb <= ya:
            continue
        xsl = np.arange(xa, xb) % w
        X, Y = np.meshgrid(np.arange(xa, xb), np.arange(ya, yb))
        d = ((X - x0) / r) ** 2 + ((Y - y0) / (r * 0.8)) ** 2
        m = np.clip((1 - d) * 3, 0, 1)
        lit = np.clip(0.75 + 0.5 * ((x0 - X) * 0.4 + (y0 - Y)) / r, 0.35, 1.3)
        c = base * shade[i] * lit[..., None]
        sub = img[ya:yb][:, xsl]
        img[ya:yb, xsl] = sub * (1 - m[..., None]) + c * m[..., None]
        a[ya:yb, xsl] = np.maximum(a[ya:yb][:, xsl], m)
    top = 14 + 6 * pnoise(1, w, 1, 80, 42)[0]
    a *= np.clip((yy - top[None, :]) / 3.0 + 1, 0, 1)
    a = np.maximum(a, (yy > top[None, :] + 8).astype(np.float32))
    img *= (1 - 0.55 * np.clip(yy / h, 0, 1) ** 1.3)[..., None]
    gaps = np.array([36, 34, 32], np.float32) * (1 - 0.4 * np.clip(yy / h, 0, 1))[..., None]
    filled = np.where((img.sum(-1) < 1)[..., None], gaps, img)
    out = np.zeros((h, w, 4), np.uint8)
    out[..., :3] = filled.clip(0, 255).astype(np.uint8)
    out[..., 3] = (a.clip(0, 1) * 255).astype(np.uint8)
    return _save(out, "ballast.png", "RGBA")


def make_plank(n=1024):
    """Horizontal planks (8 to the tile) painted bauxite, worn at the edges to grey timber, grain under the paint."""
    rng = np.random.default_rng(51)
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    ph = n / 8
    p = (yy // ph).astype(np.int32)
    v = (yy - p * ph) / ph
    warp = pnoise(n, n, 6, 2, 52) * 6
    grain = (np.sin((yy + warp + p * 23) * 0.9) * 0.5 + 0.5) ** 3
    paint_ = np.array([122, 54, 38], np.float32) * rng.uniform(0.9, 1.08, 8)[p][..., None]
    img = paint_ * (1 + 0.08 * pnoise(n, n, 3, 3, 53)[..., None] + 0.06 * (grain[..., None] - 0.2))
    wearf = pnoise(n, n, 30, 10, 54) * 0.6 + 1.2 * np.clip(1 - np.minimum(v, 1 - v) / 0.1, 0, 1) ** 2
    chip = np.clip((wearf - 1.5) / 0.2, 0, 1)
    wood = np.array([96, 86, 72], np.float32) * (0.8 + 0.3 * grain[..., None])
    img = img * (1 - chip[..., None]) + wood * chip[..., None]
    img *= (1 - 0.7 * np.exp(-((1 - v) * ph / 2.2) ** 2))[..., None]                 # joint shadow
    img += (np.exp(-((v - 0.03) * ph / 1.6) ** 2) * 18)[..., None]                    # lit plank top
    img *= (1 + 0.05 * pnoise(n, n, 2, 2, 55))[..., None]
    return _save(img.clip(0, 255).astype(np.uint8), "plank.png")


def make_coal(n=1024):
    """Coal lumps: dark facets, a few bright glints, seamless."""
    rng = np.random.default_rng(61)
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    # Worley distance to jittered points on a periodic grid
    g = 24
    pts = (np.stack(np.meshgrid(np.arange(g), np.arange(g)), -1).reshape(-1, 2) + rng.uniform(0.1, 0.9, (g * g, 2))) * (n / g)
    d1 = np.full((n, n), 1e9, np.float32); d2 = np.full((n, n), 1e9, np.float32)
    idn = np.zeros((n, n), np.int32)
    for k, (px, py) in enumerate(pts):
        for ox in (-n, 0, n):
            for oy in (-n, 0, n):
                qx, qy = px + ox, py + oy
                if qx < -n / g * 2 or qx > n + n / g * 2 or qy < -n / g * 2 or qy > n + n / g * 2:
                    continue
                x0, x1 = int(max(0, qx - n / g * 1.6)), int(min(n, qx + n / g * 1.6))
                y0, y1 = int(max(0, qy - n / g * 1.6)), int(min(n, qy + n / g * 1.6))
                if x1 <= x0 or y1 <= y0:
                    continue
                d = np.hypot(xx[y0:y1, x0:x1] - qx, yy[y0:y1, x0:x1] - qy)
                s1, s2, si = d1[y0:y1, x0:x1], d2[y0:y1, x0:x1], idn[y0:y1, x0:x1]
                closer = d < s1
                s2[:] = np.where(closer, s1, np.minimum(s2, d))
                si[:] = np.where(closer, k, si)
                s1[:] = np.where(closer, d, s1)
    edge = np.clip((d2 - d1) / 3.0, 0, 1)
    face = rng.uniform(0.5, 1.3, g * g)[idn]
    # facet lighting: gradient of d1 within each cell
    gy, gx = np.gradient(d1)
    lit = np.clip(0.5 + 0.6 * (-gx * 0.6 - gy * 0.8), 0, 1.4)
    base = 20 + 26 * face * lit
    img = np.stack([base, base * 1.0, base * 1.06], -1)
    img *= (0.35 + 0.65 * edge)[..., None]
    glint = (lit > 1.15) * (rng.uniform(0, 1, g * g)[idn] > 0.55) * edge
    img += (glint * 70)[..., None]
    img += pnoise(n, n, 300, 300, 62)[..., None] * 3
    return _save(img.clip(0, 255).astype(np.uint8), "coal.png")


def make_embers(n=1024):
    """Burning embers: black-red charred lumps with orange glow in the cracks between them (seamless)."""
    coal = np.asarray(Image.open(PREP / "coal.png")).astype(np.float32) if (PREP / "coal.png").exists() else None
    if coal is None:
        make_coal(n)
        coal = np.asarray(Image.open(PREP / "coal.png")).astype(np.float32)
    lum = coal.mean(-1) / 80.0
    crack = np.clip(1 - lum * 2.2, 0, 1) ** 1.5
    heat = np.clip(pnoise(n, n, 6, 6, 71) * 0.5 + 0.6, 0, 1.2) * crack
    glow = blur(heat, 2.0)
    img = np.stack([coal[..., 0] * 1.25 + 10, coal[..., 1] * 0.75, coal[..., 2] * 0.6], -1)
    img += glow[..., None] * np.array([250, 92, 34], np.float32)
    img += (np.clip(glow - 0.6, 0, 1) ** 2)[..., None] * np.array([40, 120, 60], np.float32)
    return _save(img.clip(0, 255).astype(np.uint8), "embers.png")


def make_chips(n=512):
    """Enamel chips (black iron showing) and fine scratches: alpha = wear."""
    rng = np.random.default_rng(81)
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    a = np.zeros((n, n), np.float32)
    for _ in range(55):
        x0, y0 = rng.uniform(0, n, 2)
        ang = rng.uniform(-0.4, 0.4)
        L = rng.uniform(15, 110)
        dx, dy = np.cos(ang), np.sin(ang)
        t = (xx - x0) * dx + (yy - y0) * dy
        d = np.abs(-(xx - x0) * dy + (yy - y0) * dx)
        a += np.clip(1 - d / 0.8, 0, 1) * ((t > 0) & (t < L)) * rng.uniform(0.2, 0.55)
    a += np.clip((pnoise(n, n, 50, 50, 82) - 2.05) / 0.3, 0, 1)
    a += np.clip(pnoise(n, n, 140, 140, 83) - 1.8, 0, 1) * 0.4
    out = np.zeros((n, n, 4), np.uint8)
    out[..., :3] = 30
    out[..., 3] = (np.clip(a, 0, 1) * 255).astype(np.uint8)
    return _save(out, "chips.png", "RGBA")


def make_smoke(n=256):
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    r = np.hypot(xx - n / 2, yy - n / 2) / (n / 2)
    turb = pnoise(n, n, 10, 10, 91) * 0.5 + pnoise(n, n, 30, 30, 92) * 0.3
    a = np.clip(1 - r * (1 + 0.22 * turb), 0, 1) ** 1.6
    out = np.zeros((n, n, 4), np.uint8)
    lum = 225 + 20 * turb
    out[..., 0] = lum.clip(0, 255); out[..., 1] = (lum - 4).clip(0, 255); out[..., 2] = (lum - 10).clip(0, 255)
    out[..., 3] = (a * 255).astype(np.uint8)
    return _save(out, "smoke.png", "RGBA")


JOBS = {"brick.png": make_brick, "stone.png": make_stone, "ballast.png": make_ballast, "plank.png": make_plank,
        "coal.png": make_coal, "embers.png": make_embers, "chips.png": make_chips, "smoke.png": make_smoke}


def make(force=False):
    out = []
    for name, fn in JOBS.items():
        p = PREP / name
        out.append(p if (p.exists() and not force) else fn())
    return out


if __name__ == "__main__":
    only = [a for a in sys.argv[1:] if not a.startswith("--")]
    if only:
        for name in only:
            print(globals()["make_" + name]())
    else:
        for p in make(force="--force" in sys.argv):
            print(p)
