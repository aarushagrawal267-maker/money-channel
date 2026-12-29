"""The textures of this film: THE STEPWELL AT SUNRISE (a sandstone stepwell wall seen straight on). scene.py draws
every plaque, block, step and word; this file makes the surfaces (tiled with drawImageRect, never an image shader)
and soft shadows.

Writes (once; --force redoes it) into assets/prep/:
  wall.png     the stepwell wall: honey sandstone ashlar in courses (block tints, bedding lines, chisel tooling,
               weathering) with one inverted V of stair flights (Chand Baori style): sawtooth flights projecting from
               the wall, sunlit tread edges, cast shadows down-right (RGB, seamless both ways, 1024 px = WALL_TILE).
  grain.png    sandstone grain alone, mid-grey around 1.0 (RGB, seamless, multiplied over the true-scale blocks).
  granite.png  polished black granite: dark speckle with grey and white feldspar flecks (RGB, seamless).
  gilt.png     gold leaf laid in squares: seams, burnish streaks, tone changes (RGB, seamless).
  shadow.png   a soft round contact shadow (RGBA, 128 px).
  rshadow.png  a soft rounded-rect shadow (RGBA, 256 x 128).

    python3 films/177_step_up_sip_10_percent/make_board.py [--force] [name ...]
"""
import pathlib
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

WALL_TILE = 2600.0                 # world px covered by one wall.png (1024 px)
GRAIN_TILE = 900.0                 # world px covered by one grain.png (512 px)
GRANITE_TILE = 1400.0              # world px covered by one granite.png (1024 px)
GILT_TILE = 420.0                  # world px covered by one gilt.png (256 px)

SAND = (206, 160, 113)
MORTAR = (150, 110, 78)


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


def grain_arr(h, w, seed=0):
    fine = pnoise(h, w, 1.2, 1.2, 11 + seed)
    bed = pnoise(h, w, 40.0, 3.0, 12 + seed)           # horizontal bedding
    mott = pnoise(h, w, 5.0, 5.0, 13 + seed)
    cloud = pnoise(h, w, 2.0, 2.0, 14 + seed)
    return 1 + 0.035 * fine + 0.03 * bed + 0.04 * mott + 0.05 * cloud


def grain(n=512):
    k = grain_arr(n, n, 3)
    rng = np.random.default_rng(4)
    pits = rng.random((n, n)) < 0.0025                 # tiny dark pits
    k = np.where(pits, k * 0.80, k)
    img = np.clip(200 * k, 0, 255)
    return _save(np.repeat(img[..., None], 3, axis=2).astype(np.uint8), "grain.png", "RGB")


def wall(n=1024):
    S = 2
    N = n * S
    rng = np.random.default_rng(21)
    base = np.array(SAND, np.float32)[None, None, :] * grain_arr(N, N, 7)[..., None]
    img = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8), "RGB")
    d = ImageDraw.Draw(img, "RGBA")
    # ashlar: 16 courses per tile, blocks of varied length; joints wrap across the tile edges
    ch = N // 16
    for r in range(16):
        y0 = r * ch
        x = int(rng.uniform(0, 180 * S))
        while x < N + 400 * S:
            bw = int(rng.uniform(90, 210) * S)
            tint = rng.uniform(-1, 1)
            warm = rng.uniform(-1, 1)
            col = (int(14 * tint + 10 * warm), int(12 * tint), int(10 * tint - 8 * warm))
            a = int(rng.uniform(14, 34))
            for xx in (x - N, x):                      # wrap
                rr = [xx + 2 * S, y0 + 2 * S, xx + bw - 2 * S, y0 + ch - 2 * S]
                fill = (128 + col[0], 128 + col[1], 128 + col[2], a)
                d.rectangle(rr, fill=(max(0, min(255, SAND[0] + col[0])), max(0, min(255, SAND[1] + col[1])),
                                      max(0, min(255, SAND[2] + col[2])), a))
                # weathering: a darker band along the block's bottom, a lighter top arris
                d.rectangle([rr[0], rr[3] - 10 * S, rr[2], rr[3]], fill=(90, 60, 40, 26))
                d.rectangle([rr[0], rr[1], rr[2], rr[1] + 3 * S], fill=(255, 236, 200, 40))
                # chisel tooling: short diagonal strokes
                for _ in range(int(bw / (14 * S))):
                    tx = rng.uniform(rr[0] + 6 * S, rr[2] - 6 * S)
                    ty = rng.uniform(rr[1] + 8 * S, rr[3] - 8 * S)
                    L = rng.uniform(6, 16) * S
                    d.line([tx, ty, tx + L * 0.5, ty - L], fill=(100, 70, 48, 22), width=S)
                _ = fill
            x += bw
        # bed joint
        d.rectangle([0, y0, N, y0 + 2 * S], fill=MORTAR + (190,))
    # head joints (drawn after so they sit on top)
    rng2 = np.random.default_rng(21)
    for r in range(16):
        y0 = r * ch
        x = int(rng2.uniform(0, 180 * S))
        while x < N + 400 * S:
            bw = int(rng2.uniform(90, 210) * S)
            for _ in range(4):                          # keep the rng in step with the loop above
                rng2.uniform(-1, 1)
            for _ in range(int(bw / (14 * S))):
                rng2.uniform(0, 1), rng2.uniform(0, 1), rng2.uniform(0, 1)
            for xx in (x - N, x):
                d.rectangle([xx, y0, xx + 2 * S, y0 + ch], fill=MORTAR + (190,))
            x += bw
    # the flights: an inverted V; 16 steps up from the left edge to a landing at the centre, 16 down to the right
    tread, rise = 26 * S, 26 * S
    nst = 15
    land = N - 2 * nst * tread                          # the landing's width
    base_y = int(N * 0.86)
    thick = 3 * rise
    poly_cast, poly_top, treads = [], [], []
    xs = 0
    pts = [(0, base_y)]
    for i in range(nst):
        y = base_y - (i + 1) * rise
        pts += [(xs + i * tread, y), (xs + (i + 1) * tread, y)]
        treads.append((xs + i * tread, y, xs + (i + 1) * tread))
    xl = nst * tread
    ytop = base_y - nst * rise
    pts += [(xl + land, ytop)]
    treads.append((xl, ytop, xl + land))
    for i in range(nst):
        y = ytop + (i + 1) * rise
        x0_ = xl + land + i * tread
        pts += [(x0_, y), (x0_ + tread, y)]
        if i < nst - 1:
            treads.append((x0_, y, x0_ + tread))
    pts += [(N, base_y)]
    # soffit (bottom edge): straight lines under the flights
    bot = [(N, base_y + thick), (xl + land + 0.5 * tread, ytop + thick), (xl - 0.5 * tread, ytop + thick),
           (0, base_y + thick)]
    poly = pts + bot
    # cast shadow on the wall, down-right
    sh = Image.new("L", (N, N), 0)
    ds = ImageDraw.Draw(sh)
    off = (22 * S, 30 * S)
    for dx in (-N, 0, N):
        ds.polygon([(x + off[0] + dx, y + off[1]) for x, y in poly], fill=150)
    sh = sh.filter(ImageFilter.GaussianBlur(9 * S))
    arr = np.asarray(img, np.float32)
    k = 1 - np.asarray(sh, np.float32)[..., None] / 255 * np.array([0.55, 0.52, 0.42])
    img = Image.fromarray(np.clip(arr * k, 0, 255).astype(np.uint8), "RGB")
    d = ImageDraw.Draw(img, "RGBA")
    # the projecting flight itself: lighter stone, its own grain
    fl = Image.new("L", (N, N), 0)
    ImageDraw.Draw(fl).polygon(poly, fill=255)
    fl_arr = np.asarray(fl, np.float32)[..., None] / 255
    stone2 = np.array((218, 172, 124), np.float32)[None, None, :] * grain_arr(N, N, 9)[..., None]
    arr = np.asarray(img, np.float32)
    arr = arr * (1 - fl_arr) + stone2 * fl_arr
    img = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB")
    d = ImageDraw.Draw(img, "RGBA")
    # step joints inside the flight (vertical lines under each riser), soffit edge
    for (x0_, y, x1_) in treads:
        d.line([x0_, y, x0_, y + thick * 0.9], fill=(120, 86, 58, 120), width=S)
    d.line(bot[1:3], fill=(90, 62, 42, 200), width=2 * S)
    d.line([bot[0], bot[1]], fill=(90, 62, 42, 200), width=2 * S)
    d.line([bot[2], bot[3]], fill=(90, 62, 42, 200), width=2 * S)
    # sunlit treads (the top surfaces, seen a little from above) and a dark riser edge on the right of each
    for (x0_, y, x1_) in treads:
        d.rectangle([x0_, y, x1_, y + 4 * S], fill=(255, 238, 200, 230))
        d.rectangle([x0_, y + 4 * S, x1_, y + 6 * S], fill=(140, 100, 66, 140))
    for i in range(nst):                                # down-going risers face right: in shade
        x0_ = xl + land + i * tread
        y = ytop + i * rise
        d.rectangle([x0_, y + 4 * S, x0_ + 4 * S, y + rise], fill=(95, 64, 44, 150))
    small = img.resize((n, n), Image.LANCZOS)
    return _save(np.asarray(small), "wall.png", "RGB")


def granite(n=1024):
    rng = np.random.default_rng(31)
    base = 20 + 7 * pnoise(n, n, 1.0, 1.0, 32) + 6 * pnoise(n, n, 6.0, 6.0, 33)
    img = np.repeat(base[..., None], 3, axis=2)
    img[..., 2] += 2.5
    # flecks: grey crystals, a few white feldspar
    for k, (cnt, lo, hi, rmax) in enumerate(((9000, 45, 90, 2.2), (1800, 110, 170, 1.8), (260, 190, 235, 1.5))):
        ys = rng.integers(0, n, cnt)
        xs = rng.integers(0, n, cnt)
        vals = rng.uniform(lo, hi, cnt)
        rs = rng.uniform(0.6, rmax, cnt)
        for y, x, v, r in zip(ys, xs, vals, rs):
            ri = int(np.ceil(r))
            for dy in range(-ri, ri + 1):
                for dx in range(-ri, ri + 1):
                    if dx * dx + dy * dy <= r * r:
                        img[(y + dy) % n, (x + dx) % n] = v
    return _save(np.clip(img, 0, 255).astype(np.uint8), "granite.png", "RGB")


def gilt(n=256):
    rng = np.random.default_rng(41)
    g = np.array((226, 178, 76), np.float32)
    k = 1 + 0.05 * pnoise(n, n, 4.0, 4.0, 42) + 0.025 * pnoise(n, n, 1.0, 1.0, 43)
    img = g[None, None, :] * k[..., None]
    leaf = 64
    for by in range(0, n, leaf):
        for bx in range(0, n, leaf):
            t = rng.uniform(-0.07, 0.07)
            img[by:by + leaf, bx:bx + leaf] *= 1 + t
            img[by:by + 2, bx:bx + leaf] *= 0.86            # leaf seams
            img[by:by + leaf, bx:bx + 2] *= 0.86
    streak = pnoise(n, n, 1.0, 30.0, 44)                    # burnish streaks
    img *= (1 + 0.04 * streak)[..., None]
    return _save(np.clip(img, 0, 255).astype(np.uint8), "gilt.png", "RGB")


def shadow(n=128):
    y, x = np.mgrid[0:n, 0:n]
    r = np.hypot(x - n / 2 + 0.5, y - n / 2 + 0.5) / (n / 2)
    a = np.clip(1 - r, 0, 1) ** 2.2
    img = np.zeros((n, n, 4), np.uint8)
    img[..., 3] = (a * 255).astype(np.uint8)
    return _save(img, "shadow.png", "RGBA")


def rshadow(w=256, h=128):
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).rounded_rectangle([w * 0.18, h * 0.22, w * 0.82, h * 0.78], radius=h * 0.12, fill=255)
    m = m.filter(ImageFilter.GaussianBlur(h * 0.12))
    img = np.zeros((h, w, 4), np.uint8)
    img[..., 3] = np.asarray(m)
    return _save(img, "rshadow.png", "RGBA")


MAKERS = dict(wall=wall, grain=grain, granite=granite, gilt=gilt, shadow=shadow, rshadow=rshadow)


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
