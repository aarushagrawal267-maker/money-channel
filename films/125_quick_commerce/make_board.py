"""The textures of this film: THE TEN-MINUTE CITY. An invented Indian city at night seen from straight above: dense
flat roofs with black water tanks, sodium-lit lanes, a dark bay. scene.py draws the coast, the arterial roads, the
promenade lamps, the dark stores, the ten-minute rings, the riders' light trails and every word; this file makes the
seamless textures they sit on (all tiled or sampled with drawImageRect, never an image shader).

Writes (once; --force redoes it) into assets/prep/:
  city.png    the roof fabric of a dense neighbourhood at night: irregular blocks split into lots, each roof its own
              slate tone with a parapet shadow, black water tanks, stair rooms, AC boxes, a few lit skylights and
              courtyard trees; lanes between them lit by sodium lamps. 2048 px = 4096 world px, seamless.
  sea.png     the bay at night: near-black blue water, long low swell, fine ripples catching a little light.
              1024 px = 4096 world px, seamless.
  trees.png   a park's canopy at night: dark round crowns, a few path lamps. 1024 px = 2048 world px, seamless.

    python3 films/125_quick_commerce/make_board.py [--force] [name ...]
"""
import json
import pathlib
import sys

import numpy as np
from PIL import Image, ImageDraw

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

CITY_W = 4096.0          # world px of one city tile
SEA_W = 4096.0
TREES_W = 2048.0


def pnoise(h, w, sy, sx, seed):
    """Periodic (tileable) noise, unit std: sy / sx = cut-off in cycles across the tile (anisotropic)."""
    rng = np.random.default_rng(seed)
    n = rng.standard_normal((h, w))
    fy = np.fft.fftfreq(h)[:, None] * h / sy
    fx = np.fft.fftfreq(w)[None, :] * w / sx
    out = np.real(np.fft.ifft2(np.fft.fft2(n) * np.exp(-(fx ** 2 + fy ** 2))))
    return ((out - out.mean()) / (out.std() + 1e-9)).astype(np.float32)


def blur(a, r):
    """Periodic gaussian blur (FFT), r in px; keeps the tile seamless."""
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


class Wrap:
    """Draw rectangles / ellipses on a numpy layer with wrap-around (the tile is seamless)."""

    def __init__(self, n):
        self.n = n

    def rects(self, x0, y0, x1, y1):
        n = self.n
        for dx in (-n, 0, n):
            for dy in (-n, 0, n):
                a, b, c, d = x0 + dx, y0 + dy, x1 + dx, y1 + dy
                if c > 0 and a < n and d > 0 and b < n:
                    yield max(0, int(round(a))), max(0, int(round(b))), min(n, int(round(c))), min(n, int(round(d)))


# ------------------------------------------------------------------ the city
def split_blocks(rng, x0, y0, x1, y1, depth, out, street):
    """Recursive split of a rectangle into blocks separated by streets. street(depth) = street width (px)."""
    w, h = x1 - x0, y1 - y0
    if depth > 5 or (w < 150 and h < 150) or (depth >= 3 and rng.random() < 0.22):
        out.append((x0, y0, x1, y1))
        return
    sw = street(depth)
    if w > h * rng.uniform(0.8, 1.25):
        c = x0 + w * rng.uniform(0.35, 0.65)
        split_blocks(rng, x0, y0, c - sw / 2, y1, depth + 1, out, street)
        split_blocks(rng, c + sw / 2, y0, x1, y1, depth + 1, out, street)
    else:
        c = y0 + h * rng.uniform(0.35, 0.65)
        split_blocks(rng, x0, y0, x1, c - sw / 2, depth + 1, out, street)
        split_blocks(rng, x0, c + sw / 2, x1, y1, depth + 1, out, street)


def split_lots(rng, x0, y0, x1, y1, out, min_side=26):
    w, h = x1 - x0, y1 - y0
    if (w < min_side * 2.2 and h < min_side * 2.2) or (w * h < 3200 and rng.random() < 0.5):
        out.append((x0, y0, x1, y1))
        return
    gap = rng.choice([0.0, 0.0, 1.5, 3.0])
    if w > h:
        c = x0 + w * rng.uniform(0.3, 0.7)
        split_lots(rng, x0, y0, c - gap / 2, y1, out, min_side)
        split_lots(rng, c + gap / 2, y0, x1, y1, out, min_side)
    else:
        c = y0 + h * rng.uniform(0.3, 0.7)
        split_lots(rng, x0, y0, x1, c - gap / 2, out, min_side)
        split_lots(rng, x0, c + gap / 2, x1, y1, out, min_side)


def make_city(n=2048):
    """Night roofs of a dense neighbourhood, seen from above (0.5 px per world px). Main streets every ~1024 world
    px (4 per tile each way, each nudged a little, written to city_grid.json so the riders' trails can follow them);
    inside each cell an irregular split into blocks by side streets, then lots split by narrow lanes."""
    PREP.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(125)
    W = Wrap(n)
    lum = np.zeros((n, n), np.float32)          # roof brightness
    tint = np.zeros((n, n), np.float32)         # 0 = slate roof, 1 = warm concrete, -1 = blue tarp
    roof = np.zeros((n, n), np.float32)         # 1 where a roof is
    tanks = np.zeros((n, n), np.float32)
    sky = np.zeros((n, n), np.float32)          # lit skylights / terrace lamps
    tree = np.zeros((n, n), np.float32)
    lamps = np.zeros((n, n), np.float32)        # point lamps (cores)
    street_glow = np.zeros((n, n), np.float32)  # the sodium wash along streets
    NM = 4
    step = n / NM
    xs = [i * step + (rng.uniform(-40, 40) if i else 0.0) for i in range(NM)]
    ys = [j * step + (rng.uniform(-40, 40) if j else 0.0) for j in range(NM)]
    wx = [float(rng.choice([18, 20, 22])) for _ in range(NM)]
    wy = [float(rng.choice([18, 20, 22])) for _ in range(NM)]
    side = []                                    # side streets (x0, y0, x1, y1) for their lamps
    def split(x0, y0, x1, y1, depth, out):
        w, h = x1 - x0, y1 - y0
        if depth > 7 or (w < 70 and h < 70) or (depth >= 4 and rng.random() < 0.25):
            out.append((x0, y0, x1, y1))
            return
        sw = [9, 8, 7, 6, 5, 4, 3, 3][depth]
        if w > h * rng.uniform(0.75, 1.3):
            c = x0 + w * rng.uniform(0.3, 0.7)
            side.append((c, y0, c, y1, sw))
            split(x0, y0, c - sw / 2, y1, depth + 1, out)
            split(c + sw / 2, y0, x1, y1, depth + 1, out)
        else:
            c = y0 + h * rng.uniform(0.3, 0.7)
            side.append((x0, c, x1, c, sw))
            split(x0, y0, x1, c - sw / 2, depth + 1, out)
            split(x0, c + sw / 2, x1, y1, depth + 1, out)
    blocks = []
    for i in range(NM):
        for j in range(NM):
            x0 = xs[i] + wx[i] / 2
            x1 = (xs[i + 1] if i < NM - 1 else n + xs[0]) - wx[(i + 1) % NM] / 2
            y0 = ys[j] + wy[j] / 2
            y1 = (ys[j + 1] if j < NM - 1 else n + ys[0]) - wy[(j + 1) % NM] / 2
            split(x0, y0, x1, y1, 0, blocks)
    for (bx0, by0, bx1, by1) in blocks:
        lots = []
        split_lots(rng, bx0, by0, bx1, by1, lots, min_side=9)
        courtyard = rng.random() < 0.2
        for (x0, y0, x1, y1) in lots:
            if x1 - x0 < 3 or y1 - y0 < 3:
                continue
            if courtyard and rng.random() < 0.15:              # an open courtyard with a tree
                cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
                r = max(3.0, min(x1 - x0, y1 - y0) * 0.5)
                yy, xx = np.ogrid[int(cy - r):int(cy + r) + 1, int(cx - r):int(cx + r) + 1]
                m = np.clip(1 - np.hypot(xx - cx, yy - cy) / r, 0, 1)
                ys_, xs_ = np.mod(yy, n), np.mod(xx, n)
                tree[ys_, xs_] = np.maximum(tree[ys_, xs_], m ** 0.6)
                continue
            v = rng.uniform(0.62, 1.0)
            tt = rng.choice([0.0, 1.0, -1.0], p=[0.62, 0.33, 0.05])
            for a, b, c, d in W.rects(x0, y0, x1, y1):
                lum[b:d, a:c] = v
                tint[b:d, a:c] = tt
                roof[b:d, a:c] = 1.0
            for a, b, c, d in W.rects(x1 - 1.5, y0, x1, y1):        # parapet shadow (south-east edges darker)
                lum[b:d, a:c] *= 0.6
            for a, b, c, d in W.rects(x0, y1 - 1.5, x1, y1):
                lum[b:d, a:c] *= 0.65
            area = (x1 - x0) * (y1 - y0)
            for _ in range(rng.integers(0, int(min(3, area / 220)) + 1)):
                kind = rng.random()
                px = rng.uniform(x0 + 2, max(x0 + 3, x1 - 5))
                py = rng.uniform(y0 + 2, max(y0 + 3, y1 - 5))
                if kind < 0.5:                                   # black water tank (round)
                    r = rng.uniform(1.8, 3.2)
                    yy, xx = np.ogrid[int(py - r - 2):int(py + r + 3), int(px - r - 2):int(px + r + 3)]
                    d = np.hypot(xx - px, yy - py)
                    ys_, xs_ = np.mod(yy, n), np.mod(xx, n)
                    tanks[ys_, xs_] = np.maximum(tanks[ys_, xs_], np.clip(r + 0.8 - d, 0, 1))
                elif kind < 0.72:                                # stair room (darker, with a shadow)
                    sw, sh = rng.uniform(4, 8), rng.uniform(4, 7)
                    for a, b, c, d in W.rects(px, py, px + sw, py + sh):
                        lum[b:d, a:c] *= 0.75
                    for a, b, c, d in W.rects(px + sw, py + 1, px + sw + 1.5, py + sh + 1.5):
                        lum[b:d, a:c] *= 0.55
                elif kind < 0.86:                                # AC box (light grey)
                    for a, b, c, d in W.rects(px, py, px + 2.5, py + 2):
                        lum[b:d, a:c] = 1.2
                else:                                            # a lit skylight / terrace lamp
                    for a, b, c, d in W.rects(px, py, px + rng.uniform(1.5, 3), py + rng.uniform(1.5, 2.5)):
                        sky[b:d, a:c] = rng.uniform(0.5, 1.0)
    # lamps: side streets (sparse, dimmer), main streets (both kerbs, a continuous wash)
    for (ax, ay, bx, by, sw) in side:
        L = np.hypot(bx - ax, by - ay)
        per = 26 + 4 * (9 - sw)
        for i in range(int(L / per)):
            if rng.random() < 0.3:
                continue
            u = (i + rng.uniform(0.2, 0.8)) * per / max(L, 1)
            x, y = ax + (bx - ax) * u, ay + (by - ay) * u
            lamps[int(y) % n, int(x) % n] = rng.uniform(0.3, 0.6) * sw / 9
        for a, b, c, d in W.rects(min(ax, bx) - sw / 2, min(ay, by) - sw / 2, max(ax, bx) + sw / 2, max(ay, by) + sw / 2):
            street_glow[b:d, a:c] = np.maximum(street_glow[b:d, a:c], 0.18 * sw / 9)
    for i in range(NM):
        for a, b, c, d in W.rects(xs[i] - wx[i] / 2, 0, xs[i] + wx[i] / 2, n):
            street_glow[b:d, a:c] = 1.0
        for sd in (-1, 1):
            x = xs[i] + sd * (wx[i] / 2 - 2)
            y = rng.uniform(0, 30)
            while y < n:
                lamps[int(y) % n, int(x) % n] = rng.uniform(0.6, 0.9)
                y += rng.uniform(26, 36)
    for j in range(NM):
        for a, b, c, d in W.rects(0, ys[j] - wy[j] / 2, n, ys[j] + wy[j] / 2):
            street_glow[b:d, a:c] = 1.0
        for sd in (-1, 1):
            y = ys[j] + sd * (wy[j] / 2 - 2)
            x = rng.uniform(0, 30)
            while x < n:
                lamps[int(y) % n, int(x) % n] = rng.uniform(0.6, 0.9)
                x += rng.uniform(26, 36)
    # colour
    base_lane = np.array([9, 10, 16], np.float32)
    slate = np.array([36, 40, 52], np.float32)
    warm = np.array([48, 44, 42], np.float32)
    tarp = np.array([24, 40, 68], np.float32)
    grain = 1 + 0.07 * pnoise(n, n, 300, 300, 7) + 0.05 * pnoise(n, n, 40, 40, 8)
    col = np.where((tint > 0.5)[..., None], warm, np.where((tint < -0.5)[..., None], tarp, slate))
    img = base_lane[None, None, :] * (1 - roof[..., None]) + col * (lum * grain)[..., None] * roof[..., None]
    img *= (1 + 0.12 * pnoise(n, n, 6, 6, 9))[..., None]               # broad weathering across roofs
    img = img * (1 - tanks[..., None]) + np.array([7, 7, 9], np.float32) * tanks[..., None]
    rim = np.clip(blur(tanks, 0.7) - tanks, 0, 1)
    img += rim[..., None] * np.array([30, 33, 40], np.float32)
    tr = blur(tree, 1.0)
    img = img * (1 - tr[..., None]) + (np.array([10, 20, 15], np.float32) * (0.7 + 0.5 * pnoise(n, n, 200, 200, 11)[..., None])) * tr[..., None]
    wash = blur(street_glow, 3.0)
    img += np.array([120, 70, 24], np.float32) * np.clip(wash, 0, 1)[..., None] * 0.55     # sodium on the asphalt
    img += np.array([255, 150, 50], np.float32) * np.clip(blur(street_glow, 14.0), 0, 1)[..., None] * 0.10   # spill on roofs
    pool = blur(lamps, 5.0) * 70
    core = blur(lamps, 0.8) * 4
    img += np.array([255, 160, 60], np.float32) * np.clip(pool, 0, 1.0)[..., None] * 0.22
    img += np.array([255, 214, 150], np.float32) * np.clip(core, 0, 1)[..., None] * 0.75
    img += np.array([255, 226, 170], np.float32) * np.clip(sky, 0, 1)[..., None] * 0.85
    img += np.array([255, 190, 120], np.float32) * np.clip(blur(sky, 2.5) * 5, 0, 1)[..., None] * 0.22
    k = CITY_W / n
    json.dump({"tile": CITY_W, "xs": [x * k for x in xs], "ys": [y * k for y in ys],
               "wx": [w * k for w in wx], "wy": [w * k for w in wy]}, open(PREP / "city_grid.json", "w"), indent=1)
    return _save(img.clip(0, 255).astype(np.uint8), "city.png")


def make_sea(n=1024):
    """The bay at night: deep blue-black water, a long low swell, fine ripples catching a little light."""
    swell = pnoise(n, n, 6, 2.5, 21)
    rip = pnoise(n, n, 90, 26, 22)
    fine = pnoise(n, n, 260, 60, 23)
    v = 1 + 0.16 * swell + 0.08 * rip
    img = np.array([11, 19, 36], np.float32)[None, None, :] * v[..., None]
    gl = np.clip(fine * 0.7 + rip * 0.5 - 1.7, 0, None)
    img += np.array([70, 92, 125], np.float32) * np.clip(gl, 0, 1)[..., None] * 0.55
    return _save(img.clip(0, 255).astype(np.uint8), "sea.png")


def make_trees(n=1024):
    """A park's canopy at night: dark round crowns (0.5 px per world px)."""
    rng = np.random.default_rng(31)
    can = np.zeros((n, n), np.float32)
    for _ in range(900):
        x, y, r = rng.uniform(0, n), rng.uniform(0, n), rng.uniform(8, 22)
        yy, xx = np.ogrid[int(y - r):int(y + r) + 1, int(x - r):int(x + r) + 1]
        m = np.clip(1 - np.hypot(xx - x, yy - y) / r, 0, 1) ** 0.5
        ys, xs = np.mod(yy, n), np.mod(xx, n)
        can[ys, xs] = np.maximum(can[ys, xs], m * rng.uniform(0.6, 1.0))
    leaf = 1 + 0.25 * pnoise(n, n, 160, 160, 32)
    img = np.array([5, 9, 8], np.float32)[None, None, :] + np.array([14, 28, 20], np.float32)[None, None, :] * (can * leaf)[..., None]
    return _save(img.clip(0, 255).astype(np.uint8), "trees.png")


def make(force=False):
    jobs = {"city.png": make_city, "sea.png": make_sea, "trees.png": make_trees}
    out = []
    for name, fn in jobs.items():
        p = PREP / name
        ok = p.exists() and (name != "city.png" or (PREP / "city_grid.json").exists())
        out.append(p if (ok and not force) else fn())
    return out


if __name__ == "__main__":
    only = [a for a in sys.argv[1:] if not a.startswith("--")]
    if only:
        for name in only:
            print(globals()["make_" + name]())
    else:
        for p in make(force="--force" in sys.argv):
            print(p)
