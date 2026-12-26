"""The textures and sprites of this film: A KIRANA LANE AT NIGHT (and the kiln). scene.py draws the shutters' rolls,
the shelf, the fire, the cartons, the notices and every word; this file makes the surfaces and the small repeated
pieces (all tiled or placed with drawImageRect, never an image shader).

Writes (once; --force redoes it) into assets/prep/:
  shutter_<c>.png   a corrugated steel rolling shutter (RGB, seamless): 8 slats per tile (a curled hinge, a lit lip,
                    a shallow bulge, a shadow), brushed enamel in colour <c> (blue, green, ochre, maroon, grey) with
                    mottle, chips to grey steel, rust blooms along the hinges and rust tears running down.
                    512 px = SHUTTER_W world px.
  plaster.png       a lime-washed lane wall (RGB, seamless): stains, damp tide-lines, hairline cracks, a few patches
                    where the plaster has fallen off the brick. 1024 px = PLASTER_W world px.
  firebrick.png     buff refractory brick in running bond with soot (RGB, seamless). 576 x 512 px = FIREBRICK_W wide.
  kraft.png         corrugated kraft board (RGB, seamless): fibres and faint flutes. 512 px = KRAFT_W world px.
  paper.png         cheap off-white paper (RGB, seamless). 512 px = PAPER_W world px.
  cloth.png         red ledger cloth, a fine weave (RGB, seamless). 256 px = CLOTH_W world px.
  wood.png          an old teak counter top, planks running across (RGB, seamless). 1024 px = WOOD_W world px.
  pack_<c>.png      one instant-noodle pillow pack (RGBA, 192 x 136): crimped ends, a bulge, a gloss band, NO mark.
                    yellow = the market leader's colour (plain, no logo); green, blue, rose = the other brands.

    python3 films/134_maggi_ban_320_crore/make_board.py [--force] [name ...]
"""
import math
import pathlib
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

SHUTTER_W = 1024.0
SLAT = SHUTTER_W / 8            # one slat = 128 world px
PLASTER_W = 2400.0
FIREBRICK_W = 1800.0
KRAFT_W = 1100.0
PAPER_W = 1600.0
CLOTH_W = 520.0
WOOD_W = 2600.0
PACK_PX = (192, 136)

SHUTTER_COLOURS = {
    "blue": (52, 86, 140),
    "green": (58, 116, 84),
    "ochre": (176, 128, 46),
    "maroon": (126, 44, 40),
    "grey": (104, 110, 116),
}
PACK_COLOURS = {
    "yellow": (246, 190, 26),
    "green": (54, 150, 82),
    "blue": (48, 104, 196),
    "rose": (200, 58, 112),
}


def pnoise(h, w, sy, sx, seed):
    """Periodic (tileable) noise, unit std: sy / sx = cut-off in cycles across the tile."""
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


def blur(a, r):
    if a.ndim == 2:
        im = Image.fromarray(np.clip(a * 255, 0, 255).astype(np.uint8), "L")
        return np.asarray(im.filter(ImageFilter.GaussianBlur(r)), np.float32) / 255
    raise ValueError


def wrap_blur(a, r):
    """Gaussian blur of a 2-D float array (0..1) that keeps the tile seamless (pad by wrapping)."""
    p = int(r * 3) + 2
    big = np.pad(a, p, mode="wrap")
    return blur(big, r)[p:-p, p:-p]


# ------------------------------------------------------------------ the shutter
def make_shutter(name, base, n=512, seed=0):
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    sl = n / 8.0                                         # 64 px per slat
    u = (yy % sl) / sl                                   # 0..1 down one slat
    # profile: hinge groove (dark) -> lit lip -> shallow bulge -> shadow under the next curl
    prof = np.where(u < 0.06, 0.35 + 3.0 * u,
           np.where(u < 0.16, 1.18 - 1.2 * (u - 0.06),
           np.where(u < 0.86, 0.80 + 0.22 * np.cos((u - 0.40) / 0.46 * math.pi * 0.5) ** 2,
                    0.86 - 2.6 * (u - 0.86))))
    prof = prof.astype(np.float32)
    mott = 0.06 * pnoise(n, n, 6, 3, seed + 1) + 0.035 * pnoise(n, n, 40, 2, seed + 2)          # brushed, streaky
    grime = np.clip(0.5 + 0.5 * pnoise(n, n, 3, 2, seed + 3), 0, 1) ** 2 * 0.22
    grime += np.clip(u - 0.6, 0, 1) * 0.25                                                  # dirt sits on each slat
    rgb = np.stack([np.full((n, n), base[i] / 255.0, np.float32) for i in range(3)], -1)
    paint_v = (prof * (1 + mott) * (1 - grime))[..., None]
    out = rgb * paint_v
    rng = np.random.default_rng(seed + 9)
    steel = np.array([0.52, 0.53, 0.55], np.float32)
    # chips: small blobs where the enamel is gone (grey steel)
    chip = np.zeros((n, n), np.float32)
    for _ in range(26):
        cx, cy = rng.integers(0, n), rng.integers(0, n)
        r = rng.uniform(2.0, 7.0)
        d = ((xx - cx + n / 2) % n - n / 2) ** 2 / (r * rng.uniform(1.0, 2.6)) ** 2 + ((yy - cy + n / 2) % n - n / 2) ** 2 / r ** 2
        chip = np.maximum(chip, np.clip(1.4 - d, 0, 1))
    chip *= np.clip(0.4 + 0.6 * pnoise(n, n, 60, 60, seed + 4), 0, 1)
    out = out * (1 - chip[..., None]) + (steel * prof[..., None] * 0.95) * chip[..., None]
    # rust: blooms along the hinge lines and tears running down
    rust_c = np.array([0.46, 0.22, 0.09], np.float32)
    bloom = np.zeros((n, n), np.float32)
    hinge = np.exp(-((u - 0.03) / 0.05) ** 2)
    rb = np.clip(pnoise(n, n, 8, 18, seed + 5) - 0.9, 0, None) * hinge
    bloom += rb
    tears = np.zeros((n, n), np.float32)
    for _ in range(14):
        x0 = rng.integers(0, n)
        y0 = rng.integers(0, 8) * sl + 2
        ln = rng.uniform(40, 220)
        w = rng.uniform(1.2, 3.5)
        dx = ((xx - x0 + n / 2) % n - n / 2)
        dy = (yy - y0) % n
        tears = np.maximum(tears, np.exp(-(dx / w) ** 2) * np.clip(1 - dy / ln, 0, 1) * (dy < ln))
    rust = np.clip(bloom * 1.4 + tears * 0.55, 0, 1)
    rust = wrap_blur(rust, 0.8)
    rust *= np.clip(0.6 + 0.5 * pnoise(n, n, 30, 30, seed + 6), 0, 1)
    out = out * (1 - rust[..., None]) + (rust_c * (0.7 + 0.5 * prof[..., None])) * rust[..., None]
    out = np.clip(out, 0, 1)
    return _save((out * 255).astype(np.uint8), f"shutter_{name}.png")


# ------------------------------------------------------------------ the lane wall
def make_plaster(n=1024):
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    big = pnoise(n, n, 3, 3, 31)
    mid = pnoise(n, n, 12, 12, 32)
    fine = pnoise(n, n, 120, 120, 33)
    v = 0.62 + 0.07 * big + 0.035 * mid + 0.025 * fine
    # damp tide-lines (vertical drips from the top of the tile, wrapping)
    drip = np.clip(pnoise(n, n, 1.5, 40, 34), 0, None) * 0.07
    v -= drip
    # hairline cracks: random walks
    rng = np.random.default_rng(35)
    crack = np.zeros((n, n), np.float32)
    for _ in range(7):
        x, y = rng.uniform(0, n), rng.uniform(0, n)
        a = rng.uniform(0, 2 * math.pi)
        for _s in range(rng.integers(90, 260)):
            a += rng.normal(0, 0.35)
            x = (x + math.cos(a) * 1.6) % n
            y = (y + math.sin(a) * 1.6) % n
            crack[int(y), int(x)] = 1.0
    crack = wrap_blur(crack, 0.7)
    v -= np.clip(crack * 2.2, 0, 0.3)
    v = np.clip(v, 0, 1)
    rgb = np.stack([v * 1.02, v * 0.98, v * 0.88], -1)
    # distemper: a faded sea-green wash over the lower part of the tile, patchy
    wash = np.clip(0.5 + 0.8 * pnoise(n, n, 2, 2, 36), 0, 1) * 0.35
    rgb = rgb * (1 - wash[..., None]) + (rgb * np.array([0.78, 0.98, 0.92], np.float32)) * wash[..., None]
    # fallen patches: brick showing
    brick = np.zeros((n, n), np.float32)
    for (cx, cy, r) in ((210, 690, 70), (770, 260, 54), (560, 900, 40)):
        d = np.sqrt(((xx - cx + n / 2) % n - n / 2) ** 2 + (((yy - cy + n / 2) % n - n / 2) * 1.4) ** 2)
        edge = r * (1 + 0.25 * pnoise(n, n, 30, 30, int(cx)))
        brick = np.maximum(brick, np.clip((edge - d) / 6, 0, 1))
    bh, bw = 22, 66
    row = (yy // bh).astype(int)
    bx = (xx + (row % 2) * bw / 2) % bw
    by = yy % bh
    mortar = ((bx < 4) | (by < 4)).astype(np.float32)
    brc = np.stack([0.55 + 0.05 * mid, 0.30 + 0.03 * mid, 0.22 + 0.02 * mid], -1)
    brc = brc * (1 - mortar[..., None]) + np.array([0.6, 0.57, 0.5], np.float32) * mortar[..., None]
    rgb = rgb * (1 - brick[..., None]) + brc * brick[..., None]
    rim = np.clip(brick * (1 - brick) * 4, 0, 1)
    rgb *= (1 - 0.35 * rim[..., None])
    return _save((np.clip(rgb, 0, 1) * 255).astype(np.uint8), "plaster.png")


def make_firebrick(w=576, h=512):
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    bh, bw = 64, 192
    row = (yy // bh).astype(int)
    bx = (xx + (row % 2) * bw / 2) % bw
    by = yy % bh
    m = 5
    mortar = ((bx < m) | (by < m)).astype(np.float32)
    bid = (row * 7 + ((xx + (row % 2) * bw / 2) // bw).astype(int)) % 13
    tone = 0.85 + 0.03 * (bid % 5)
    n1 = np.real(np.fft.ifft2(np.fft.fft2(np.random.default_rng(41).standard_normal((h, w)))
                              * np.exp(-((np.fft.fftfreq(h)[:, None] * h / 30) ** 2 + (np.fft.fftfreq(w)[None, :] * w / 30) ** 2))))
    n1 = (n1 - n1.mean()) / n1.std()
    soot = np.clip(0.5 + 0.5 * pnoise(h, w, 3, 3, 42), 0, 1) ** 1.5
    v = tone * (1 + 0.05 * n1) * (1 - 0.55 * soot)
    edge = np.clip(1 - np.minimum(np.minimum(bx - m, bw - bx), np.minimum(by - m, bh - by)) / 6, 0, 1)
    v *= 1 - 0.18 * edge
    rgb = np.stack([v * 0.86, v * 0.70, v * 0.50], -1)
    rgb = rgb * (1 - mortar[..., None]) + np.array([0.30, 0.27, 0.23], np.float32) * (1 - 0.5 * soot[..., None]) * mortar[..., None]
    return _save((np.clip(rgb, 0, 1) * 255).astype(np.uint8), "firebrick.png")


def make_kraft(n=512):
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    v = 0.70 + 0.05 * pnoise(n, n, 4, 4, 51) + 0.03 * pnoise(n, n, 160, 30, 52)
    flute = 0.03 * np.sin(xx / n * 2 * math.pi * 64)
    v += flute
    rgb = np.stack([v * 0.86, v * 0.64, v * 0.40], -1)
    return _save((np.clip(rgb, 0, 1) * 255).astype(np.uint8), "kraft.png")


def make_paper(n=512):
    v = 0.92 + 0.025 * pnoise(n, n, 6, 6, 61) + 0.015 * pnoise(n, n, 200, 200, 62)
    rgb = np.stack([v * 0.99, v * 0.96, v * 0.86], -1)
    return _save((np.clip(rgb, 0, 1) * 255).astype(np.uint8), "paper.png")


def make_cloth(n=256):
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    weave = 0.5 + 0.25 * np.sin(xx / n * 2 * math.pi * 64) * np.sin(yy / n * 2 * math.pi * 64)
    v = 0.78 + 0.12 * weave + 0.05 * pnoise(n, n, 8, 8, 71)
    rgb = np.stack([v * 0.66, v * 0.10, v * 0.09], -1)
    return _save((np.clip(rgb, 0, 1) * 255).astype(np.uint8), "cloth.png")


def make_wood(n=1024):
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    planks = 4
    ph = n // planks
    v = np.zeros((n, n), np.float32)
    for p in range(planks):
        sl = slice(p * ph, (p + 1) * ph)
        g = pnoise(n, n, 40, 1.5, 80 + p)
        f = pnoise(n, n, 10, 4, 90 + p)
        rings = np.sin((yy / n * 30 + 2.5 * f + 0.9 * p) * math.pi) * 0.5 + 0.5
        v[sl] = (0.42 + 0.05 * g - 0.07 * rings ** 5 + 0.03 * (p % 2))[sl]
    for p in range(planks):
        y = p * ph
        v[(y - 2) % n] -= 0.14; v[(y - 1) % n] -= 0.2; v[y % n] -= 0.1; v[(y + 1) % n] += 0.04
    rgb = np.stack([v * 1.22, v * 0.78, v * 0.46], -1)
    return _save((np.clip(rgb, 0, 1) * 255).astype(np.uint8), "wood.png")


def make_pack(name, base, size=PACK_PX):
    """A plain instant-noodle pillow pack seen face on: crimped left and right seals, a soft bulge, a gloss band."""
    w, h = size
    s = 4
    W, H = w * s, h * s
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    nx, ny = (xx / W - 0.5) * 2, (yy / H - 0.5) * 2
    body = (np.abs(ny) < 0.86 - 0.06 * nx ** 8) & (np.abs(nx) < 0.97)
    seal = np.abs(nx) > 0.84
    teeth = (np.abs(nx) > 0.96 - 0.03 * (np.sin(ny * 40) > 0))
    shape = body & ~teeth
    bulge = np.clip(1 - (nx * 0.92) ** 6 - (ny * 0.95) ** 4, 0, 1)
    light = 0.62 + 0.42 * bulge - 0.12 * ny
    gloss = np.exp(-((ny + 0.38 + 0.18 * nx) / 0.10) ** 2) * (np.abs(nx) < 0.8) * 0.45
    rgb = np.stack([np.full((H, W), base[i] / 255.0) for i in range(3)], -1) * light[..., None]
    rgb = rgb + gloss[..., None]
    crimp = seal * (0.82 + 0.18 * (np.sin(ny * 70) > 0))
    rgb = np.where(seal[..., None], rgb * crimp[..., None], rgb)
    # a pale panel where a label would be (left blank: no brand, no mark)
    panel = (np.abs(nx + 0.05) < 0.42) & (np.abs(ny - 0.1) < 0.34)
    rgb = np.where(panel[..., None], rgb * 0.82 + 0.18 * np.array([1.0, 0.97, 0.88]) * light[..., None], rgb)
    a = shape.astype(np.float32)
    img = np.dstack([np.clip(rgb, 0, 1), a])
    im = Image.fromarray((img * 255).astype(np.uint8), "RGBA").resize((w, h), Image.LANCZOS)
    return _save(np.asarray(im), f"pack_{name}.png", "RGBA")


def make(force=False, only=()):
    jobs = {f"shutter_{k}.png": (lambda k=k, v=v, i=i: make_shutter(k, v, seed=100 + 10 * i))
            for i, (k, v) in enumerate(SHUTTER_COLOURS.items())}
    jobs.update({"plaster.png": make_plaster, "firebrick.png": make_firebrick, "kraft.png": make_kraft,
                 "paper.png": make_paper, "cloth.png": make_cloth, "wood.png": make_wood})
    jobs.update({f"pack_{k}.png": (lambda k=k, v=v: make_pack(k, v)) for k, v in PACK_COLOURS.items()})
    for name, fn in jobs.items():
        if only and name.split(".")[0] not in only:
            continue
        if force or not (PREP / name).exists():
            fn()


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    make(force="--force" in sys.argv, only=tuple(args))
    print("assets/prep:", sorted(p.name for p in PREP.glob("*.png")))
