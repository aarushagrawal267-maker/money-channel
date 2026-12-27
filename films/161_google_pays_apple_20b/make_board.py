"""The textures of this film: THE EXCHANGE (a telephone switchboard at night, seen straight on).
scene.py draws the light, lamps, cords, strips, nixie tubes and every word; this file makes the surfaces (tiled with
drawImageRect, never an image shader) and small sprites.

Writes (once; --force redoes it) into assets/prep/:
  panel.png    black Bakelite jack panel (RGB, seamless): near-black with a faint warm mottle and polish streaks, and a
               grid of unused jacks (dark nickel ferrules) in pairs of rows under thin engraved rules. 1024 px =
               PANEL_W world px; the jack pitch is PANEL_W / 8.
  ivory.png    ivory grain (L, seamless, 256 px): multiplied over designation strips and toll tickets.
  mesh.png     the honeycomb anode mesh of a nixie tube (RGBA, seamless, 256 px; grey lines on transparent).
  shadow.png   a soft round contact shadow (RGBA, 128 px).
  rshadow.png  a soft rounded-rect shadow (RGBA, 256 x 128) for strips, tickets and tubes.

    python3 films/161_google_pays_apple_20b/make_board.py [--force] [name ...]
"""
import math
import pathlib
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

PANEL_W = 1200.0                   # world px covered by one panel.png
JACKS = 8                          # jacks across one tile (pitch 150 world px)
BAKE = (17, 14, 13)                # the Bakelite (a hair of warm brown)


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


def panel(n=1024):
    rng = np.random.default_rng(161)
    drift = pnoise(n, n, 2.0, 2.0, 11)
    mott = pnoise(n, n, 10.0, 10.0, 12)
    fine = pnoise(n, n, 320.0, 320.0, 13)
    streak = pnoise(n, n, 1.5, 40.0, 14)                       # polish streaks running across
    k = 1.0 + 0.10 * drift + 0.07 * mott + 0.08 * fine + 0.06 * streak
    img = np.array(BAKE, np.float32)[None, None, :] * k[..., None]
    p = n / JACKS                                              # jack pitch in tile px (128)
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32) + 0.5
    # thin engraved rules between row pairs (a darker groove with a lit lower lip)
    for ry in (0.0, n / 2):
        d = np.abs(((yy - ry) + n / 2) % n - n / 2)
        img *= (1 - 0.45 * np.exp(-(d / 1.6) ** 2))[..., None]
        img += (np.exp(-((((yy - ry - 3.0) + n / 2) % n - n / 2) / 1.2) ** 2) * 10.0)[..., None]
    # jacks: a nickel ferrule (bright ring, dark bore) on rows at 1/4 and 3/4 of each half
    jx = (xx % p) - p / 2
    for cy in (n * 0.25, n * 0.75):
        jy = ((yy - cy) + n / 2) % n - n / 2
        r = np.hypot(jx, jy)
        ring = np.exp(-((r - 17.0) / 3.2) ** 2)                # the ferrule's rim
        lit = np.clip(0.55 - jy / 40.0 - jx / 80.0, 0.15, 1.0) # light from the top left
        img = img * (1 - 0.6 * ring[..., None]) + (ring * lit * 92.0)[..., None] * np.array([1.0, 0.98, 0.94])[None, None, :]
        bore = r < 12.5
        img = np.where(bore[..., None], img * 0.18, img)
        shine = np.exp(-((jx + 5) ** 2 + (jy + 6) ** 2) / 18.0) * (r < 15)
        img += (shine * 26.0)[..., None]
    # small dark jewel sockets between the jacks (unlit lamps), on the row lines' upper side
    for cy in (n * 0.25 - 40.0, n * 0.75 - 40.0):
        jy = ((yy - cy) + n / 2) % n - n / 2
        r = np.hypot(jx, jy)
        cap = r < 7.0
        img = np.where(cap[..., None], img * 0.55 + np.array([40, 22, 8], np.float32)[None, None, :] * 0.5, img)
        img += (np.exp(-((r - 8.0) / 1.5) ** 2) * 22.0)[..., None]
    # a few hairline scratches
    sc = Image.new("L", (n, n), 0)
    d = ImageDraw.Draw(sc)
    for i in range(55):
        x, y = rng.uniform(0, n), rng.uniform(0, n)
        ang = rng.normal(0.1, 0.5)
        ln = rng.uniform(15, 90)
        x1, y1 = x + ln * math.cos(ang), y + ln * math.sin(ang)
        for ox in (-n, 0, n):
            for oy in (-n, 0, n):
                d.line([x + ox, y + oy, x1 + ox, y1 + oy], fill=int(rng.integers(10, 28)), width=1)
    sc = np.asarray(sc.filter(ImageFilter.GaussianBlur(0.6)), np.float32) / 255.0
    img += sc[..., None] * np.array([70, 66, 60], np.float32)[None, None, :]
    return _save(np.clip(img, 0, 255).astype(np.uint8), "panel.png", "RGB")


def ivory(n=256):
    a = pnoise(n, n, 50.0, 50.0, 31) * 0.5 + pnoise(n, n, 12.0, 12.0, 32) * 0.4 + pnoise(n, n, 6.0, 90.0, 33) * 0.35
    v = 236 + 9 * a
    return _save(np.clip(v, 0, 255).astype(np.uint8), "ivory.png", "L")


def mesh(n=256):
    """Honeycomb: hexagons with flat tops, 8 across the tile (seamless)."""
    s = 3
    N = n * s
    im = Image.new("L", (N, N), 0)
    d = ImageDraw.Draw(im)
    cols = 8
    w = N / cols                                               # hex width (point to point = w / 0.75 ... approx)
    R = w / 1.5
    h = math.sqrt(3) * R
    rows = int(round(N / h))
    h = N / rows
    R = h / math.sqrt(3)
    w = N / cols
    for cx_i in range(-1, cols + 2):
        for cy_i in range(-1, rows + 2):
            cx = cx_i * w
            cy = cy_i * h + (h / 2 if cx_i % 2 else 0.0)
            pts = [(cx + R * 1.02 * math.cos(math.radians(60 * k)), cy + R * 1.02 * math.sin(math.radians(60 * k)))
                   for k in range(7)]
            d.line(pts, fill=255, width=int(2.2 * s))
    im = im.resize((n, n), Image.LANCZOS)
    a = np.asarray(im, np.float32)
    arr = np.dstack([np.full((n, n, 3), 150, np.float32), a * 0.9]).astype(np.uint8)
    return _save(arr, "mesh.png", "RGBA")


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


def _lamp(name, rgb, lit, n=128):
    """A jewel lamp cap seen straight on (RGBA): faceted glass dome radius 0.22 n in a nickel bezel (0.27 n); lit
    lamps carry a soft halo out to 0.5 n. Drawn at 2.0x a lamp's radius... see scene.LampField."""
    yy, xx = (np.mgrid[0:n, 0:n].astype(np.float32) + 0.5) / n - 0.5
    r = np.hypot(xx, yy)
    ang = np.arctan2(yy, xx)
    rgb = np.array(rgb, np.float32)
    out = np.zeros((n, n, 4), np.float32)
    # halo
    if lit:
        h = np.clip(1 - r / 0.5, 0, 1) ** 2.2
        out[..., :3] += rgb[None, None, :] * h[..., None]
        out[..., 3] = h * 200
    # bezel
    bez = (r > 0.215) & (r < 0.275)
    shade = 0.55 + 0.45 * np.clip(-(xx + yy) / 0.39, -1, 1)
    bz = np.stack([190 * shade, 192 * shade, 196 * shade], -1)
    out[..., :3] = np.where(bez[..., None], bz, out[..., :3])
    out[..., 3] = np.where(bez, 255, out[..., 3])
    # glass dome with facets (12 wedges, alternating) and a hot centre when lit
    g = r <= 0.215
    facet = 0.86 + 0.14 * (np.floor((ang + math.pi) / (math.pi / 6)) % 2)
    if lit:
        core = np.clip(1 - r / 0.215, 0, 1)
        col = rgb[None, None, :] * (0.72 + 0.28 * core[..., None]) * facet[..., None] + 255 * core[..., None] ** 3 * 0.75
    else:
        col = rgb[None, None, :] * 0.16 * facet[..., None] + 10
    spec = np.exp(-(((xx + 0.07) ** 2 + (yy + 0.08) ** 2) / 0.0012)) * 200
    col = col + spec[..., None]
    out[..., :3] = np.where(g[..., None], col, out[..., :3])
    out[..., 3] = np.where(g, 255, out[..., 3])
    arr = np.clip(out, 0, 255).astype(np.uint8)
    return _save(arr, name, "RGBA")


def lamps():
    _lamp("lamp_off.png", (255, 150, 40), False)
    _lamp("lamp_amber.png", (255, 162, 36), True)
    _lamp("lamp_white.png", (214, 232, 255), True)
    _lamp("lamp_red.png", (255, 52, 40), True)
    return PREP / "lamp_off.png"


MAKERS = dict(panel=panel, ivory=ivory, mesh=mesh, shadow=shadow, rshadow=rshadow, lamp_off=lamps)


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
