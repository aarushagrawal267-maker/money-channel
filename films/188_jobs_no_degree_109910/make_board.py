"""The surfaces of this film: THE HOISTWAY AT NIGHT (a two-car lift shaft in a tower going up, seen straight on).
scene.py draws the story and the steel (the painted words, the rails and brackets, the floor lines and stencilled floor
numbers, the two cars, the plates, the lamps); this file makes the textures, all tiled with drawImageRect (never an
image shader). No brand, maker, union or company mark anywhere.

World geometry (world px; x right, y down). Floor k of the shaft is the line y = -k * FLOOR_PX (ground landing k = 0
at y = 0; the pit below it). TRUE SCALE: one floor = $10,000 a year.
  left lane  x -4000 .. -500  (centre XL = -2250): the electricians' car
  pillar     x  -500 ..  500  (the concrete pillar between the lanes, with the rails of both cars)
  right lane x   500 .. 4000  (centre XR = +2250): the elevator installers' car

Writes (once; --force redoes it) into assets/prep/:
  concrete.png  board-formed concrete, seamless: horizontal form boards (grain, joints), form-panel seams, tie-hole
                cones, bug holes, a pour line at every floor, water and rust streaks. CON_TILE_W x CON_TILE_H world px
                per tile (2 floors tall), RGB.
  crelief.png   the same concrete as relief only (grey, flat ~ 0.93): multiplied over paint on the wall, so pores,
                joints and tie holes show through the marking paint.
  steel.png     brushed stainless (grey, seamless, 512 px): plates and car panels.
  paper.png     off-white paper fibre (grey, seamless, 512 px): the diploma.
  shadow.png    a soft round contact shadow (RGBA, 128 px); rshadow.png a soft rounded-rect shadow (RGBA, 256 x 128).

    python3 films/188_jobs_no_degree_109910/make_board.py [--force] [name ...]
"""
import pathlib
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

FLOOR_PX = 800.0                           # one floor (world px) = $10,000 a year
XL, XR = -2250.0, 2250.0                   # lane centres
LANE_W = 3500.0                            # lane width
PILLAR = (-500.0, 500.0)                   # the concrete pillar between the lanes
CON_TILE_W, CON_TILE_H = 2400.0, 2 * FLOOR_PX   # world px per concrete tile
CON_TEX_W, CON_TEX_H = 1440, 960           # texels per tile (0.6 texel per world px)
BASE = np.array((100, 100, 97), np.float32)   # the concrete's grey (before the lamp light)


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
    tmp.replace(out)                          # atomic: render workers may call make() at once
    return out


def _wrap_blur(a, r):
    """Gaussian blur with wrap-around (keeps the tile seamless)."""
    h, w = a.shape
    fy = np.fft.fftfreq(h)[:, None]
    fx = np.fft.fftfreq(w)[None, :]
    g = np.exp(-2 * (np.pi * r) ** 2 * (fx ** 2 + fy ** 2))
    return np.real(np.fft.ifft2(np.fft.fft2(a) * g)).astype(np.float32)


def concrete():
    H, W = CON_TEX_H, CON_TEX_W
    k = W / CON_TILE_W                       # texels per world px
    rng = np.random.default_rng(188)
    y = np.arange(H, dtype=np.float32)[:, None]
    x = np.arange(W, dtype=np.float32)[None, :]
    # form boards: 120 world px tall, each a slightly different tone, with long horizontal grain
    bh = 120 * k
    board = np.floor(y / bh).astype(int) % int(round(H / bh))
    nb = int(round(H / bh))
    tone = rng.uniform(-0.035, 0.035, nb)[board] * np.ones((1, W), np.float32)
    grain = pnoise(H, W, 90.0, 5.0, 1)                       # horizontal streaks
    grain2 = pnoise(H, W, 220.0, 14.0, 2)
    mott = pnoise(H, W, 7.0, 9.0, 3)                         # large mottling
    fine = pnoise(H, W, 300.0, 300.0, 4)                     # sand / fines
    lum = 1.0 + tone + 0.03 * grain + 0.015 * grain2 + 0.075 * mott + 0.035 * fine
    rel = 0.93 + 0.012 * grain + 0.02 * fine
    # board joints: a thin dark line, now and then a lighter fin of leaked paste just above it
    yj = (y % bh)
    joint = np.exp(-(yj / (1.3)) ** 2) + np.exp(-((bh - yj) / 1.3) ** 2)
    fin = np.exp(-((yj - bh + 3.2) / 1.2) ** 2) * (pnoise(H, W, 1.0, 40.0, 5) > 0.6)
    lum *= 1 - 0.11 * joint + 0.05 * fin
    rel *= 1 - 0.12 * joint
    # form-panel seams: vertical every 1200 world px, a horizontal one at each floor (the pour line / cold joint)
    pw = 1200 * k
    xs = x % pw
    vseam = np.exp(-(xs / 1.6) ** 2) + np.exp(-((pw - xs) / 1.6) ** 2)
    lum *= 1 - 0.16 * vseam
    rel *= 1 - 0.2 * vseam
    fh = FLOOR_PX * k
    wob = 3.0 * pnoise(1, W, 1.0, 12.0, 6)[0][None, :]
    yp = (y - wob) % fh
    pour = np.exp(-(yp / 2.2) ** 2) + np.exp(-((fh - yp) / 2.2) ** 2)
    below = np.exp(-np.clip(yp, 0, None) / (40 * k)) * (yp < fh * 0.5)
    lum *= (1 - 0.2 * pour) * (1 - 0.04 * below)
    rel *= 1 - 0.25 * pour
    # tie-hole cones: a grid 600 x 400 world px, a dark hole in a lighter shallow cone
    hole = np.zeros((H, W), np.float32)
    cone = np.zeros((H, W), np.float32)
    for cy_w in (200.0, 600.0, 1000.0, 1400.0):
        for cx_w in (300.0, 900.0, 1500.0, 2100.0):
            cy_, cx_ = cy_w * k, cx_w * k
            d = np.hypot(x - cx_, y - cy_)
            cone = np.maximum(cone, np.clip(1 - d / (40 * k), 0, 1))
            hole = np.maximum(hole, np.clip(1 - d / (14 * k), 0, 1) ** 0.6)
    lum *= (1 + 0.06 * cone) * (1 - 0.62 * hole)
    rel *= (1 + 0.03 * cone) * (1 - 0.55 * hole)
    # bug holes (surface pores), more of them in the lower part of each pour
    n_b = 1400
    px_ = rng.uniform(0, W, n_b)
    py_ = rng.uniform(0, H, n_b)
    pr = rng.uniform(1.0, 3.2, n_b) * k * 2.2
    pore = np.zeros((H, W), np.float32)
    for cx_, cy_, r in zip(px_, py_, pr):
        x0, x1 = int(cx_ - r - 2), int(cx_ + r + 3)
        y0, y1 = int(cy_ - r - 2), int(cy_ + r + 3)
        yy, xx = np.mgrid[y0:y1, x0:x1]
        d = np.hypot(xx - cx_, yy - cy_)
        v = np.clip(1.2 - d / r, 0, 1)
        pore[yy % H, xx % W] = np.maximum(pore[yy % H, xx % W], v)
    lum *= 1 - 0.45 * pore
    rel *= 1 - 0.6 * pore
    # water streaks (vertical, from the pour lines) and faint rust bleeding from the tie holes
    streak = np.clip(pnoise(H, W, 3.0, 110.0, 7), 0, None)
    streak *= np.clip(pnoise(H, W, 2.0, 30.0, 8) + 0.3, 0, 1)
    lum *= 1 - 0.05 * streak
    rust = _wrap_blur(hole, 2.0)
    rust_run = np.zeros_like(rust)
    for s in range(1, 40):                                 # drips run down from each hole
        rust_run += np.roll(rust, s, axis=0) * np.exp(-s / 14.0)
    rust_run = np.clip(rust_run / (rust_run.max() + 1e-9), 0, 1) * (pnoise(H, W, 2.0, 60.0, 9) > -0.2)
    col = BASE[None, None, :] * lum[..., None]
    col *= (1 + 0.025 * pnoise(H, W, 5.0, 5.0, 10))[..., None] * np.array((1.0, 1.0, 0.985))[None, None, :]
    rust_rgb = np.array((118, 74, 44), np.float32)
    ra = (0.28 * rust_run)[..., None]
    col = col * (1 - ra) + rust_rgb * lum[..., None] * ra
    _save(np.clip(col, 0, 255).astype(np.uint8), "concrete.png", "RGB")
    relief = np.clip(rel, 0, 1) * 255
    return _save(np.stack([relief.astype(np.uint8)] * 3, -1), "crelief.png", "RGB")


def steel(n=512):
    brush = pnoise(n, n, 260.0, 3.0, 21)
    brush2 = pnoise(n, n, 60.0, 1.5, 22)
    blot = pnoise(n, n, 4.0, 4.0, 23)
    lum = np.clip(0.86 + 0.035 * brush + 0.02 * brush2 + 0.025 * blot, 0, 1)
    img = (lum * 255).astype(np.uint8)
    return _save(np.stack([img] * 3, -1), "steel.png", "RGB")


def paper(n=512):
    a = pnoise(n, n, 200.0, 200.0, 41)
    b = pnoise(n, n, 10.0, 10.0, 42)
    fib = pnoise(n, n, 400.0, 30.0, 43)
    lum = np.clip(0.965 + 0.012 * a + 0.015 * b + 0.01 * fib, 0, 1)
    img = (lum * 255).astype(np.uint8)
    return _save(np.stack([img] * 3, -1), "paper.png", "RGB")


def shadow(n=128):
    y, x = np.mgrid[0:n, 0:n].astype(np.float32)
    r = np.hypot(x - n / 2 + 0.5, y - n / 2 + 0.5) / (n / 2)
    a = np.clip(1 - r, 0, 1) ** 2.2
    img = np.zeros((n, n, 4), np.uint8)
    img[..., 3] = (a * 255).astype(np.uint8)
    return _save(img, "shadow.png", "RGBA")


def rshadow(w=256, h=128):
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).rounded_rectangle([w * 0.12, h * 0.2, w * 0.88, h * 0.8], radius=h * 0.1, fill=255)
    m = m.filter(ImageFilter.GaussianBlur(h * 0.12))
    img = np.zeros((h, w, 4), np.uint8)
    img[..., 3] = np.asarray(m)
    return _save(img, "rshadow.png", "RGBA")


MAKERS = dict(concrete=concrete, steel=steel, paper=paper, shadow=shadow, rshadow=rshadow)
FILES = dict(concrete="crelief.png")


def make(force=False, names=None):
    for name, fn in MAKERS.items():
        if names and name not in names:
            continue
        if force or not (PREP / FILES.get(name, f"{name}.png")).exists():
            fn()


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    make("--force" in sys.argv, args or None)
    print("textures in", PREP)
