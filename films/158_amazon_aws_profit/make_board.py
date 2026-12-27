"""The textures of this film: THE COLD AISLE (a data hall at night, from above). scene.py draws the tile grid, the
light, the props and every word; this file makes the surfaces (tiled with drawImageRect, never an image shader) and
the sprites.

Writes (once; --force redoes it) into assets/prep/:
  floor.png   the raised floor's vinyl (RGB, seamless): dark blue-grey anti-static vinyl with its conductive chip
              speckle, a slow tonal drift, faint trolley scuffs. 1024 px = FLOOR_W world px (4 x 4 tiles).
  perf.png    a perforated floor tile seen from above (RGBA, 512 px): powder-coated steel, a grid of round holes
              (transparent, so the cold light under the floor shows through), a bevelled edge.
  square.png  the same, small (RGBA, 128 px): one square of the true-scale fields (fewer, larger holes).
  parcel.png  a corrugated cardboard parcel from above (RGBA, 256 px): kraft board, the flap seam, a strip of clear
              tape, a plain shipping label (grey rows and a barcode: no name, no logo).
  rack.png    a server rack's roof from above (RGBA, 256 x 427 px): black powder coat, vent slots, a cable brush.

    python3 films/158_amazon_aws_profit/make_board.py [--force] [name ...]
"""
import pathlib
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

TILE = 600.0                      # one floor tile, world px
FLOOR_W = 4 * TILE                # floor.png covers 4 x 4 tiles
VINYL = (46, 52, 60)              # the vinyl, at night (scene.py lights it)
KRAFT = (196, 146, 92)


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


def floor(n=1024):
    rng = np.random.default_rng(3)
    drift = pnoise(n, n, 1.5, 1.5, 31)
    mott = pnoise(n, n, 9.0, 9.0, 32)
    fine = pnoise(n, n, 300.0, 300.0, 33)
    k = 1.0 + 0.05 * drift + 0.035 * mott + 0.03 * fine
    # trolley scuffs: long faint straight-ish streaks (wrapped)
    sc = Image.new("L", (3 * n, 3 * n), 0)
    d = ImageDraw.Draw(sc)
    for i in range(22):
        x, y = rng.uniform(0, 3 * n), rng.uniform(0, 3 * n)
        ang = rng.choice([0.0, np.pi / 2]) + rng.uniform(-0.05, 0.05)
        L_ = rng.uniform(0.3, 1.2) * n
        for j in range(2):
            o = j * rng.uniform(25, 45)
            dx, dy = np.cos(ang) * L_, np.sin(ang) * L_
            ox, oy = -np.sin(ang) * o, np.cos(ang) * o
            d.line([(x + ox, y + oy), (x + ox + dx, y + oy + dy)], fill=int(rng.integers(30, 80)), width=int(rng.integers(2, 5)))
    sc = sc.filter(ImageFilter.GaussianBlur(2.0))
    s = np.asarray(sc, np.float32) / 255.0
    scuff = sum(s[i * n:(i + 1) * n, j * n:(j + 1) * n] for i in range(3) for j in range(3))
    k += 0.10 * np.clip(scuff, 0, 1)
    base = np.array(VINYL, np.float32)
    img = base[None, None, :] * k[..., None]
    # the conductive chips: small pale and dark flecks, elongated a little
    for i in range(5200):
        x, y = int(rng.integers(0, n)), int(rng.integers(0, n))
        lv = rng.choice([1.55, 1.35, 0.6, 1.2])
        w_, h_ = int(rng.integers(1, 4)), int(rng.integers(1, 3))
        if rng.random() < 0.5:
            w_, h_ = h_, w_
        ys, xs = np.arange(y, y + h_) % n, np.arange(x, x + w_) % n
        img[np.ix_(ys, xs)] *= lv
    return _save(np.clip(img, 0, 255).astype(np.uint8), "floor.png", "RGB")


def _perf(n, holes, r_frac, name, edge=0.035):
    ss = 3
    N = n * ss
    yy, xx = np.mgrid[0:N, 0:N].astype(np.float32) / N            # 0..1
    steel = 150 + 22 * (1 - yy) + 8 * np.sin(xx * 40) * 0.2
    rng = np.random.default_rng(holes)
    steel = steel + rng.standard_normal((N, N)).astype(np.float32) * 3.0
    pitch = (1 - 2 * edge) / holes
    gx = (xx - edge) / pitch
    gy = (yy - edge) / pitch
    inside = (xx > edge) & (xx < 1 - edge) & (yy > edge) & (yy < 1 - edge)
    dx = gx - np.floor(gx) - 0.5
    dy = gy - np.floor(gy) - 0.5
    rr = np.hypot(dx, dy)
    hole = inside & (rr < r_frac)
    rim = inside & (rr >= r_frac) & (rr < r_frac + 0.07)
    steel = np.where(rim, steel * (0.78 + 0.4 * np.clip(dy, -0.5, 0.5)), steel)
    # the bevelled edge
    e = np.minimum.reduce([xx, yy, 1 - xx, 1 - yy])
    steel = np.where(e < edge * 0.45, steel * 0.62, steel)
    steel = np.where((e >= edge * 0.45) & (e < edge * 0.7), steel * 1.12, steel)
    rgb = np.stack([steel * 0.93, steel * 0.98, steel * 1.04], -1)
    alpha = np.where(hole, 0.0, 255.0)
    img = np.dstack([np.clip(rgb, 0, 255), alpha]).astype(np.uint8)
    im = Image.fromarray(img, "RGBA").resize((n, n), Image.LANCZOS)
    PREP.mkdir(parents=True, exist_ok=True)
    tmp = PREP / (name + ".tmp.png")
    im.save(tmp)
    tmp.replace(PREP / (name + ".png"))
    return PREP / (name + ".png")


def perf(n=512):
    return _perf(n, 14, 0.30, "perf")


def square(n=128):
    return _perf(n, 4, 0.37, "square", edge=0.07)


def parcel(n=256):
    ss = 3
    N = n * ss
    rng = np.random.default_rng(8)
    fib = pnoise(N, N, 6.0, 120.0, 41)                             # fibres along the board
    fine = rng.standard_normal((N, N)).astype(np.float32)
    k = 1.0 + 0.04 * fib + 0.025 * fine
    yy, xx = np.mgrid[0:N, 0:N].astype(np.float32) / N
    k *= 1.0 - 0.06 * yy                                           # light from the top
    rgb = np.array(KRAFT, np.float32)[None, None, :] * k[..., None]
    im = Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8), "RGB").convert("RGBA")
    d = ImageDraw.Draw(im)
    # the flap seam (across the middle) and the clear tape over it
    d.rectangle([0, int(0.485 * N), N, int(0.515 * N)], fill=(120, 84, 48, 255))
    tape = Image.new("RGBA", (N, N), (0, 0, 0, 0))
    td = ImageDraw.Draw(tape)
    td.rectangle([0, int(0.40 * N), N, int(0.60 * N)], fill=(235, 225, 200, 70))
    td.line([(0, int(0.40 * N)), (N, int(0.40 * N))], fill=(255, 250, 235, 120), width=ss * 2)
    td.line([(0, int(0.60 * N)), (N, int(0.60 * N))], fill=(255, 250, 235, 90), width=ss * 2)
    im = Image.alpha_composite(im, tape)
    d = ImageDraw.Draw(im)
    # a plain shipping label: grey rows and a barcode (no name, no logo)
    x0, y0, x1, y1 = int(0.56 * N), int(0.64 * N), int(0.92 * N), int(0.90 * N)
    d.rectangle([x0 + ss * 3, y0 + ss * 4, x1 + ss * 3, y1 + ss * 4], fill=(60, 40, 20, 90))
    d.rectangle([x0, y0, x1, y1], fill=(240, 238, 230, 255))
    for i, w_ in enumerate((0.7, 0.5, 0.6)):
        yy0 = y0 + int((0.12 + 0.12 * i) * (y1 - y0))
        d.rectangle([x0 + int(0.08 * (x1 - x0)), yy0, x0 + int((0.08 + 0.84 * w_) * (x1 - x0)), yy0 + ss * 3], fill=(150, 150, 150, 255))
    bx = x0 + int(0.08 * (x1 - x0))
    while bx < x1 - int(0.08 * (x1 - x0)):
        w_ = int(rng.integers(1, 4)) * ss
        d.rectangle([bx, y0 + int(0.55 * (y1 - y0)), bx + w_ - 1, y0 + int(0.88 * (y1 - y0))], fill=(30, 30, 30, 255))
        bx += w_ + int(rng.integers(1, 3)) * ss
    # edges: a darker rim (the box's top edges)
    a = np.asarray(im).astype(np.float32)
    e = np.minimum.reduce([xx, yy, 1 - xx, 1 - yy])
    a[..., :3] *= np.where(e < 0.025, 0.7, 1.0)[..., None]
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA").resize((n, n), Image.LANCZOS)
    PREP.mkdir(parents=True, exist_ok=True)
    tmp = PREP / "parcel.tmp.png"
    im.save(tmp)
    tmp.replace(PREP / "parcel.png")
    return PREP / "parcel.png"


def rack(w=256, h=427):
    ss = 3
    W, H = w * ss, h * ss
    rng = np.random.default_rng(12)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    base = 26 + 6 * (1 - yy / H) + rng.standard_normal((H, W)).astype(np.float32) * 1.6
    img = np.stack([base * 0.95, base * 0.98, base * 1.05], -1)
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), "RGB").convert("RGBA")
    d = ImageDraw.Draw(im)
    m = int(0.07 * W)
    # vent slots: two banks of slots
    for bank in (0.16, 0.56):
        for r in range(9):
            y0 = int((bank + r * 0.028) * H)
            d.rounded_rectangle([m * 2, y0, W - m * 2, y0 + int(0.012 * H)], radius=ss * 3, fill=(8, 9, 11, 255))
    # the cable brush (entry at the back)
    y0 = int(0.86 * H)
    d.rounded_rectangle([m * 2, y0, W - m * 2, y0 + int(0.05 * H)], radius=ss * 6, fill=(14, 14, 16, 255))
    for i in range(160):
        x = rng.uniform(m * 2, W - m * 2)
        d.line([(x, y0), (x + rng.uniform(-6, 6), y0 + int(0.05 * H))], fill=(40, 40, 46, 255), width=ss)
    # the rim
    d.rectangle([0, 0, W - 1, H - 1], outline=(58, 62, 70, 255), width=ss * 4)
    im = im.resize((w, h), Image.LANCZOS)
    PREP.mkdir(parents=True, exist_ok=True)
    tmp = PREP / "rack.tmp.png"
    im.save(tmp)
    tmp.replace(PREP / "rack.png")
    return PREP / "rack.png"


MAKERS = {"floor.png": floor, "perf.png": perf, "square.png": square, "parcel.png": parcel, "rack.png": rack}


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
