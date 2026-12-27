"""The textures of this film: THE MARIGOLD STALL AT NIGHT. scene.py draws the wall, the signboard, the bamboo pole,
the garland strands, the wicker tray, the kraft tags and every word; this file makes the surfaces and the flower
sprites (all tiled or placed with drawImageRect, never an image shader).

Writes (once; --force redoes it) into assets/prep/:
  wall.png     the stall's wall (RGB, seamless): old blue limewash over lime plaster, brush strokes, older pale coats
               showing through, damp patches, hairline cracks. 1024 px = WALL_W world px.
  enamel.png   the signboard (RGB, seamless): bottle-green paint brushed over planks, the plank joints across, a few
               chips down to the wood. 1024 px = ENAMEL_W world px.
  kraft.png    kraft card (RGB, seamless): warm brown, fibres and specks. 1024 px = KRAFT_W world px.
  ink.png      marker / paint / stamp wear (RGBA, seamless, alpha = where the ink did NOT take): used with kDstOut.
               1024 px = INK_W world px.
  bamboo.png   one internode of a dry bamboo pole (RGBA), seen from the side: the pole runs along x, a node ring at
               each end (tiles along x). BAMBOO_PX x BAMBOO_H px.
  mari.png     an atlas of marigold heads seen from the side as they hang on a garland (RGBA), MARI_PX square each:
               N_ORANGE orange, N_YELLOW yellow, then N_WILT wilted (brown, shrunk), a soft shadow baked below-right.
  rose.png     an atlas of rose heads from above (RGBA), ROSE_PX square: N_ROSE fresh red, then N_ROSE_W wilted.
  tray.png     a round coiled-wicker tray seen face on (RGBA), TRAY_PX square: coils, stitches, a raised rim, the
               dish shading baked in.

    python3 films/151_sensex_100_to_80000/make_board.py [--force] [name ...]
"""
import math
import pathlib
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

WALL_W = 2800.0
ENAMEL_W = 2400.0
KRAFT_W = 1600.0
INK_W = 900.0
BAMBOO_PX, BAMBOO_H = 1024, 128
MARI_PX = 160
N_ORANGE, N_YELLOW, N_WILT = 6, 4, 4
N_MARI = N_ORANGE + N_YELLOW + N_WILT
ROSE_PX = 256
N_ROSE, N_ROSE_W = 5, 3
TRAY_PX = 2048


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


def wall(n=1024):
    rng = np.random.default_rng(11)
    cloud = pnoise(n, n, 3.0, 3.0, 12)
    mid = pnoise(n, n, 14.0, 14.0, 13)
    fine = pnoise(n, n, 220.0, 220.0, 14)
    brush = pnoise(n, n, 40.0, 4.0, 15)                  # broad strokes of the limewash brush, across
    brush2 = pnoise(n, n, 9.0, 3.0, 16)
    old = np.clip(pnoise(n, n, 5.0, 5.0, 17) - 1.3, 0, None)           # older pale coats showing through, soft
    old = np.clip(old * 0.9 + 0.15 * np.clip(mid, 0, None) * (old > 0), 0, 0.55)
    damp = np.clip(pnoise(n, n, 2.2, 2.2, 18) - 0.6, 0, None)
    v = 0.50 + 0.07 * cloud + 0.05 * mid + 0.025 * fine + 0.035 * brush + 0.03 * brush2 - 0.10 * damp
    blue = np.array([58, 92, 134], np.float32)
    pale = np.array([150, 176, 196], np.float32)
    plaster = np.array([196, 190, 172], np.float32)
    rgb = blue[None, None] * (0.55 + 0.9 * v[..., None])
    k_old = old[..., None]
    rgb = rgb * (1 - 0.75 * k_old) + 0.75 * k_old * (pale * (0.8 + 0.2 * v[..., None]))
    bare = np.clip(pnoise(n, n, 9.0, 9.0, 19) - 2.0, 0, None)          # rare bare plaster
    k_bare = np.clip(bare * 3, 0, 1)[..., None]
    rgb = rgb * (1 - k_bare) + k_bare * plaster * (0.85 + 0.15 * v[..., None])
    rgb *= (1 - 0.25 * np.clip(damp, 0, 1))[..., None]
    # hairline cracks: thresholded ridges of a mid noise, thinned
    rid = np.abs(pnoise(n, n, 5.0, 5.0, 20))
    crack = np.clip((0.035 - rid) / 0.035, 0, 1) * np.clip(pnoise(n, n, 3.0, 3.0, 21) - 0.4, 0, 1)
    rgb *= (1 - 0.45 * crack)[..., None]
    rgb += rng.normal(0, 1.6, (n, n, 1))
    return _save(np.clip(rgb, 0, 255).astype(np.uint8), "wall.png", "RGB")


def enamel(n=1024, planks=4):
    rng = np.random.default_rng(31)
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    streak = pnoise(n, n, 120.0, 4.0, 32)                # brush streaks along the planks
    cloud = pnoise(n, n, 3.0, 3.0, 33)
    fine = pnoise(n, n, 200.0, 200.0, 34)
    v = 0.0 + 0.05 * streak + 0.05 * cloud + 0.02 * fine
    green = np.array([22, 78, 56], np.float32)
    rgb = green[None, None] * (1.0 + v[..., None])
    # plank joints (seamless: an integer number of planks per tile)
    py = (yy / n * planks) % 1.0
    joint = np.clip(1 - np.minimum(py, 1 - py) / 0.006, 0, 1)
    rgb *= (1 - 0.55 * joint)[..., None]
    lip = np.clip(1 - np.abs(py - 0.012) / 0.006, 0, 1)
    rgb += (lip * 14)[..., None]
    # chips down to the wood
    chip = np.clip(pnoise(n, n, 40.0, 40.0, 35) - 2.6, 0, None)
    k = np.clip(chip * 4, 0, 1)[..., None]
    wood = np.array([120, 84, 50], np.float32) * (0.9 + 0.1 * cloud[..., None])
    rgb = rgb * (1 - k) + k * wood
    rgb += rng.normal(0, 1.0, (n, n, 1))
    return _save(np.clip(rgb, 0, 255).astype(np.uint8), "enamel.png", "RGB")


def kraft(n=1024):
    rng = np.random.default_rng(61)
    cloud = pnoise(n, n, 5.0, 5.0, 62)
    fib = pnoise(n, n, 300.0, 40.0, 63)
    fib2 = pnoise(n, n, 40.0, 300.0, 64)
    v = 0.03 * cloud + 0.035 * fib + 0.02 * fib2
    base = np.array([196, 156, 104], np.float32)
    rgb = base[None, None, :] * (1.0 + v[..., None])
    for _ in range(1600):
        x, y = rng.integers(0, n, 2)
        rgb[y, x] *= rng.uniform(0.55, 0.85)
    return _save(np.clip(rgb, 0, 255).astype(np.uint8), "kraft.png", "RGB")


def ink(n=1024):
    rng = np.random.default_rng(41)
    sp = (rng.random((n, n)) ** 16).astype(np.float32)
    sp = np.clip(sp * 4.0, 0, 1)
    voids = np.clip(pnoise(n, n, 70.0, 70.0, 42) - 2.1, 0, 1) * 2.0
    press = np.clip(pnoise(n, n, 5.0, 5.0, 43) - 1.1, 0, 1) * 0.35
    a = np.clip(sp + voids + press, 0, 1)
    img = np.zeros((n, n, 4), np.uint8)
    img[..., :3] = 255
    img[..., 3] = (a * 255).astype(np.uint8)
    return _save(img, "ink.png", "RGBA")


def bamboo():
    w, h = BAMBOO_PX, BAMBOO_H
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    v = (yy + 0.5) / h * 2 - 1                            # -1 top .. 1 bottom across the culm
    inside = np.abs(v) < 0.98
    nrm = np.sqrt(np.clip(1 - v ** 2, 0, 1))
    light = 0.45 + 0.55 * np.clip(nrm * 0.8 - v * 0.45, 0, 1)        # lit from above
    fib = pnoise(h, w, 30.0, 3.0, 71)                    # fibres along x (periodic along x: tiles)
    spot = np.clip(pnoise(h, w, 6.0, 12.0, 72) - 1.2, 0, None)
    base = np.array([190, 160, 96], np.float32)
    rgb = base[None, None] * (light * (1 + 0.05 * fib) * (1 - 0.18 * spot))[..., None]
    # node rings at the tile edges (x = 0 / w): a raised ring and a darker band
    dx = np.minimum(xx, w - xx) / w
    ring = np.clip(1 - dx / 0.012, 0, 1)
    band = np.clip(1 - dx / 0.05, 0, 1)
    rgb *= (1 - 0.30 * band + 0.25 * ring)[..., None]
    rgb[..., 1] *= (1 + 0.04 * band)
    a = np.where(inside, 255, 0).astype(np.float32)
    a *= np.clip((0.98 - np.abs(v)) / 0.03, 0, 1)
    img = np.zeros((h, w, 4), np.uint8)
    img[..., :3] = np.clip(rgb, 0, 255).astype(np.uint8)
    img[..., 3] = a.astype(np.uint8)
    return _save(img, "bamboo.png", "RGBA")


def _shade_sphere(arr, cx, cy, r, amb=0.5, lx=-0.45, ly=-0.6):
    """Multiply an RGBA array by a sphere's lighting (light from up-left)."""
    h, w = arr.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    nx, ny = (xx - cx) / r, (yy - cy) / r
    nz = np.sqrt(np.clip(1 - nx ** 2 - ny ** 2, 0, 1))
    lz = math.sqrt(max(0.0, 1 - lx * lx - ly * ly))
    lam = np.clip(nx * lx + ny * ly + nz * lz, 0, 1)
    k = amb + (1 - amb) * lam
    out = arr.astype(np.float32)
    out[..., :3] *= k[..., None]
    return out


def _marigold(rng, s, up, base, wilt=False):
    S = s * up
    lay = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    cx, cy = S * 0.47, S * 0.46
    R = S * (0.36 if not wilt else 0.29)
    n_pet = 700 if not wilt else 380
    bc = tuple(int(c * 0.62) for c in base)
    d.ellipse([cx - R * 0.97, cy - R * 0.95, cx + R * 0.97, cy + R * 0.95], fill=bc + (255,))
    # petals from the back (outer) to the front (centre): each a ruffled fan (small ellipse) pointing outward
    pts = []
    for i in range(n_pet):
        rr = R * math.sqrt(rng.uniform(0.0, 1.0)) ** 0.7
        th = rng.uniform(0, 2 * math.pi)
        pts.append((rr, th))
    pts.sort(key=lambda p: -p[0])
    for rr, th in pts:
        px, py = cx + rr * math.cos(th), cy + rr * math.sin(th) * (0.96 if not wilt else 0.9)
        pl = R * rng.uniform(0.16, 0.24) * (1.0 - 0.35 * rr / R)
        pw = pl * rng.uniform(0.55, 0.8)
        ang = th + rng.uniform(-0.5, 0.5)
        g = rng.uniform(0.82, 1.12) * (0.88 + 0.22 * (1 - rr / R))
        col = tuple(int(min(255, c * g)) for c in base)
        poly = []
        for k in range(14):
            a = 2 * math.pi * k / 14
            wob = 1 + 0.12 * math.sin(a * 5 + rr)                     # ruffled edge
            ex, ey = math.cos(a) * pl * 0.5 * wob, math.sin(a) * pw * 0.5 * wob
            poly.append((px + ex * math.cos(ang) - ey * math.sin(ang), py + ex * math.sin(ang) + ey * math.cos(ang)))
        dark = tuple(int(c * 0.55) for c in col)
        d.polygon(poly, fill=col + (255,), outline=dark + (150,))
    if wilt:                                             # shrivelled: dark blotches, ragged outline
        for _ in range(70):
            rr, th = R * rng.uniform(0, 1), rng.uniform(0, 2 * math.pi)
            px, py = cx + rr * math.cos(th), cy + rr * math.sin(th)
            q = R * rng.uniform(0.05, 0.12)
            d.ellipse([px - q, py - q, px + q, py + q], fill=(60, 36, 18, 200))
    arr = np.asarray(lay).astype(np.float32)
    arr = _shade_sphere(arr, cx, cy, R * 1.05, amb=0.42 if not wilt else 0.5)
    lay = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGBA")
    # the shadow on the wall (below right)
    sh = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    ds = ImageDraw.Draw(sh)
    ox, oy = S * 0.06, S * 0.09
    ds.ellipse([cx - R + ox, cy - R + oy, cx + R + ox, cy + R * 0.96 + oy], fill=(0, 0, 0, 150))
    sh = sh.filter(ImageFilter.GaussianBlur(S * 0.035))
    return Image.alpha_composite(sh, lay)


def mari():
    s, up = MARI_PX, 3
    rng = np.random.default_rng(81)
    big = Image.new("RGBA", (s * N_MARI * up, s * up), (0, 0, 0, 0))
    cols = [(240, 118, 14)] * N_ORANGE + [(252, 190, 26)] * N_YELLOW + [(128, 82, 36)] * N_WILT
    for i, base in enumerate(cols):
        b = tuple(int(c * rng.uniform(0.94, 1.04)) for c in base)
        im = _marigold(rng, s, up, b, wilt=i >= N_ORANGE + N_YELLOW)
        big.alpha_composite(im, (i * s * up, 0))
    big = big.resize((s * N_MARI, s), Image.LANCZOS)
    return _save(np.asarray(big), "mari.png", "RGBA")


def _rose(rng, s, up, wilt=False):
    S = s * up
    lay = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    cx, cy = S * 0.48, S * 0.47
    R = S * (0.40 if not wilt else 0.33)
    base = np.array([176, 18, 36] if not wilt else [96, 40, 30], np.float32)
    # outer petals: overlapping round petals in rings; inner: a tight spiral
    rings = [(1.0, 5), (0.78, 6), (0.58, 5), (0.40, 4)]
    for j, (rf, n) in enumerate(rings):
        off = rng.uniform(0, 2 * math.pi)
        for k in range(n):
            th = off + 2 * math.pi * k / n
            pr = R * rf * 0.55
            px, py = cx + math.cos(th) * R * rf * 0.48, cy + math.sin(th) * R * rf * 0.48
            g = (0.62 + 0.13 * j) * rng.uniform(0.9, 1.08)
            col = tuple(int(min(255, c * g)) for c in base)
            d.ellipse([px - pr, py - pr, px + pr, py + pr], fill=col + (255,))
            # the petal's lit rim (toward the centre) and its dark fold
            d.arc([px - pr, py - pr, px + pr, py + pr], math.degrees(th) + 150, math.degrees(th) + 210,
                  fill=tuple(int(min(255, c * 1.45)) for c in col) + (230,), width=max(2, int(S * 0.012)))
            d.arc([px - pr, py - pr, px + pr, py + pr], math.degrees(th) - 40, math.degrees(th) + 40,
                  fill=tuple(int(c * 0.5) for c in col) + (220,), width=max(2, int(S * 0.01)))
    # the spiral heart
    for k in range(60):
        u = k / 60
        th = u * 5.5 * math.pi
        rr = R * 0.30 * (1 - u)
        px, py = cx + rr * math.cos(th), cy + rr * math.sin(th)
        w_ = S * 0.012 * (1 - 0.6 * u) + 1
        col = tuple(int(min(255, c * (0.55 + 0.25 * u))) for c in base)
        d.ellipse([px - w_, py - w_, px + w_, py + w_], fill=col + (255,))
    if wilt:
        for _ in range(40):
            rr, th = R * rng.uniform(0, 1), rng.uniform(0, 2 * math.pi)
            px, py = cx + rr * math.cos(th), cy + rr * math.sin(th)
            q = R * rng.uniform(0.04, 0.1)
            d.ellipse([px - q, py - q, px + q, py + q], fill=(40, 22, 16, 190))
    arr = np.asarray(lay).astype(np.float32)
    arr = _shade_sphere(arr, cx, cy, R * 1.1, amb=0.55)
    lay = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGBA")
    sh = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    ds = ImageDraw.Draw(sh)
    ox, oy = S * 0.04, S * 0.06
    ds.ellipse([cx - R + ox, cy - R + oy, cx + R + ox, cy + R + oy], fill=(0, 0, 0, 160))
    sh = sh.filter(ImageFilter.GaussianBlur(S * 0.03))
    return Image.alpha_composite(sh, lay)


def rose():
    s, up = ROSE_PX, 2
    rng = np.random.default_rng(91)
    n = N_ROSE + N_ROSE_W
    big = Image.new("RGBA", (s * n * up, s * up), (0, 0, 0, 0))
    for i in range(n):
        big.alpha_composite(_rose(rng, s, up, wilt=i >= N_ROSE), (i * s * up, 0))
    big = big.resize((s * n, s), Image.LANCZOS)
    return _save(np.asarray(big), "rose.png", "RGBA")


def tray():
    n = TRAY_PX
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    cx = cy = (n - 1) / 2
    r = np.hypot(xx - cx, yy - cy) / (n / 2)              # 0 centre .. 1 rim edge
    th = np.arctan2(yy - cy, xx - cx)
    coil = 46.0                                          # coils from centre to rim
    u = r * coil
    fr = u % 1.0
    ridge = np.sin(np.pi * fr) ** 0.6                    # each coil a rounded bundle
    stitches = 0.5 + 0.5 * np.sin(th * np.maximum(8, np.floor(u) * 6.0) + np.floor(u) * 1.7)
    st = np.clip((stitches - 0.82) / 0.18, 0, 1) * (np.abs(fr - 0.5) < 0.42)
    fib = pnoise(n, n, 120.0, 120.0, 101)
    base = np.array([196, 152, 84], np.float32)
    v = 0.55 + 0.4 * ridge + 0.04 * fib - 0.18 * st
    rgb = base[None, None] * v[..., None]
    rgb = rgb * (1 - 0.18 * st[..., None]) + st[..., None] * np.array([150, 108, 56]) * 0.18
    # the dish: darker toward the inner wall, a raised lit rim
    dish = np.clip((r - 0.70) / 0.22, 0, 1)
    rgb *= (1 - 0.30 * dish * (0.6 + 0.4 * np.cos(th + 2.2)))[..., None]
    rim = np.clip(1 - np.abs(r - 0.955) / 0.04, 0, 1)
    rgb = rgb * (1 + 0.35 * rim * (0.5 + 0.5 * np.cos(th + 2.3)))[..., None]
    a = np.clip((1.0 - r) / 0.006, 0, 1) * 255
    img = np.zeros((n, n, 4), np.uint8)
    img[..., :3] = np.clip(rgb, 0, 255).astype(np.uint8)
    img[..., 3] = a.astype(np.uint8)
    return _save(img, "tray.png", "RGBA")


MAKERS = {"wall.png": wall, "enamel.png": enamel, "kraft.png": kraft, "ink.png": ink, "bamboo.png": bamboo,
          "mari.png": mari, "rose.png": rose, "tray.png": tray}


def make(force=False, names=None):
    for name, fn in MAKERS.items():
        if names and name not in names:
            continue
        if force or not (PREP / name).exists():
            fn()


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    make("--force" in sys.argv, [a if a.endswith(".png") else a + ".png" for a in args] or None)
    print("textures in", PREP)
