"""The surfaces of this film: THE CLOCK ROOM AT NIGHT (inside a brick clock tower, behind the lit opal-glass dial).
scene.py draws the story (the dial, the type, the plates, the movement, the light); this file makes the textures, all
tiled with drawImageRect (never an image shader). No clock maker's, brand or agency marks anywhere.

World geometry (world px; x right, y down; 1 world px ~ 1 mm): one brick wall seen straight on.
  the dial            centre (DX, DY) = (0, -5000), glass radius RG = 1600, iron ring to RI = 1720      (A, D: lines 1, 6, 12)
  the enamel sign     under the dial, y -2950 .. -2250                                                (line 7)
  the keeper's board  left,  x -6300 .. -2900, y -6700 .. -2300                                       (B: lines 2, 3)
  the stub and tag    right, x  2900 ..  6300, y -6700 .. -2300                                       (C: lines 4, 5)
  the movement        centre, y -1750 .. +900 (plates above, the iron bed, the pendulum below)        (E: line 8)
  the IRS's words     right, x  2900 ..  6300, y -1750 .. +300                                        (line 9)
  the tokens, lesson  left,  x -6300 .. -2900, y -1750 .. +1500                                       (F: lines 10, 11)
The floor (timber) starts at y = +1500.

Writes (once; --force redoes it) into assets/prep/:
  brick.png   soot-dark red-brown brick in English bond, seamless, BRICK_TEX texels = BRICK_TILE world px (RGB).
  mortar.png  the same tile as a paint mask: 255 on the brick faces (a little grain), darker in the joints (RGB):
              sign paint and tags are multiplied by it, so the joints show through the paint.
  glass.png   opal glass mottling (luminance, seamless, 512 px).
  iron.png    cast iron: dark, pitted, a little rust (RGB, seamless, 512 px).
  paper.png   off-white paper fibre (luminance, seamless, 512 px) for the pay stub.
  kraft.png   kraft card fibre (luminance, seamless, 256 px) for the gift tag.
  shadow.png  a soft round contact shadow (RGBA, 128 px).
  rshadow.png a soft rounded-rect shadow (RGBA, 256 x 128).

    python3 films/184_tax_refund_3366/make_board.py [--force] [name ...]
"""
import math
import pathlib
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

DX, DY = 0.0, -5000.0
RG, RI = 1600.0, 1720.0
FLOOR_Y = 1500.0
WALL = (-7600.0, -10400.0, 7600.0, 4200.0)           # the brick plane drawn behind everything
BRICK_TILE = 1920.0                                  # world px per brick tile
BRICK_TEX = 1536                                     # texels per tile
BRICK_W, BRICK_H = 240.0, 80.0                       # brick pitch (world px): 8 x 24 per tile
MORTAR = 14.0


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
    tmp.replace(out)                                 # atomic: render workers may call make() at once
    return out


def _bricks():
    """Per-texel: brick id, distance into the joint (0 on a face), and the face shading, for one seamless tile."""
    n = BRICK_TEX
    s = n / BRICK_TILE                               # texels per world px
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32) / s          # world px inside the tile
    row = np.floor(yy / BRICK_H).astype(np.int32)
    # English bond: a course of stretchers (240) then a course of headers (120), offset
    header = (row % 2) == 1
    pitch = np.where(header, BRICK_W / 2, BRICK_W)
    off = np.where(header, BRICK_W / 4, 0.0)
    col = np.floor((xx + off) / pitch).astype(np.int32)
    ncol = np.round(BRICK_TILE / pitch).astype(np.int32)
    col = col % ncol
    fx = (xx + off) - np.floor((xx + off) / pitch) * pitch       # position inside the brick
    fy = yy - row * BRICK_H
    jx = np.minimum(fx, pitch - fx)
    jy = np.minimum(fy, BRICK_H - fy)
    joint = np.minimum(jx, jy)                       # world px to the nearest joint edge (centre line)
    bid = row * 64 + col + np.where(header, 4000, 0)
    return bid, joint, fx / pitch, fy / BRICK_H


def brick():
    n = BRICK_TEX
    bid, joint, u, v = _bricks()
    rng = np.random.default_rng(184)
    ids = np.unique(bid)
    tone = {i: rng.normal(0, 1) for i in ids}
    burnt = {i: rng.random() < 0.12 for i in ids}
    light = {i: rng.random() < 0.08 for i in ids}
    t = np.vectorize(tone.get)(bid).astype(np.float32)
    bu = np.vectorize(burnt.get)(bid)
    li = np.vectorize(light.get)(bid)
    base = np.array((98, 52, 40), np.float32)
    col = base[None, None, :] * (1 + 0.11 * t[..., None])
    col[bu] = col[bu] * np.array((0.62, 0.58, 0.58), np.float32)
    col[li] = col[li] * np.array((1.22, 1.16, 1.1), np.float32)
    grit = pnoise(n, n, 260.0, 260.0, 3)
    blot = pnoise(n, n, 18.0, 18.0, 4)
    soot = pnoise(n, n, 4.0, 3.0, 5)
    col *= (1 + 0.07 * grit[..., None] + 0.08 * blot[..., None])[..., :]
    col *= (0.86 + 0.10 * soot[..., None])
    # each face a little rounded: darker toward its edges
    edge = np.clip(1 - (np.abs(u - 0.5) * 2) ** 6 * 0.25 - (np.abs(v - 0.5) * 2) ** 6 * 0.3, 0.5, 1)
    col *= edge[..., None]
    pits = rng.random((n, n))
    col[pits > 0.994] *= 0.55
    # the joints: recessed sooty mortar
    m = np.clip((MORTAR / 2 - joint) / 3.0 + 0.5, 0, 1)          # 1 in the joint
    mortar = np.array((50, 45, 41), np.float32)[None, None, :] * (1 + 0.12 * grit[..., None])
    col = col * (1 - m[..., None]) + mortar * m[..., None]
    sh = np.clip((MORTAR / 2 + 6 - joint) / 6.0, 0, 1) * (1 - m)   # a dark lip where the face meets the joint
    col *= (1 - 0.25 * sh[..., None])
    im = Image.fromarray(np.clip(col, 0, 255).astype(np.uint8), "RGB").filter(ImageFilter.GaussianBlur(0.5))
    return _save(np.asarray(im), "brick.png", "RGB")


def mortar():
    n = BRICK_TEX
    bid, joint, u, v = _bricks()
    m = np.clip((MORTAR / 2 - joint) / 3.0 + 0.5, 0, 1)
    grit = pnoise(n, n, 300.0, 300.0, 13)
    lum = (0.97 + 0.03 * grit) * (1 - 0.16 * m)                  # the joints show through, faintly
    rng = np.random.default_rng(7)
    lum[rng.random((n, n)) > 0.996] *= 0.7                       # pits in the paint
    img = np.clip(lum * 255, 0, 255).astype(np.uint8)
    im = Image.fromarray(np.stack([img] * 3, -1), "RGB").filter(ImageFilter.GaussianBlur(0.7))
    return _save(np.asarray(im), "mortar.png", "RGB")


def glass(n=512):
    a = pnoise(n, n, 22.0, 22.0, 21)
    b = pnoise(n, n, 90.0, 90.0, 22)
    lum = np.clip(0.93 + 0.035 * a + 0.02 * b, 0, 1)
    img = (lum * 255).astype(np.uint8)
    return _save(np.stack([img] * 3, -1), "glass.png", "RGB")


def iron(n=512):
    a = pnoise(n, n, 160.0, 160.0, 31)
    b = pnoise(n, n, 20.0, 20.0, 32)
    r = pnoise(n, n, 12.0, 12.0, 33)
    base = np.array((44, 42, 40), np.float32)
    col = base[None, None, :] * (1 + 0.10 * a[..., None] + 0.10 * b[..., None])
    rust = np.clip(r - 1.2, 0, 1)[..., None]
    col = col * (1 - 0.5 * rust) + np.array((96, 52, 30), np.float32) * 0.5 * rust
    rng = np.random.default_rng(34)
    col[rng.random((n, n)) > 0.993] *= 0.6
    return _save(np.clip(col, 0, 255).astype(np.uint8), "iron.png", "RGB")


def paper(n=512):
    a = pnoise(n, n, 200.0, 200.0, 41)
    b = pnoise(n, n, 10.0, 10.0, 42)
    fib = pnoise(n, n, 400.0, 30.0, 43)
    lum = np.clip(0.955 + 0.015 * a + 0.02 * b + 0.012 * fib, 0, 1)
    img = (lum * 255).astype(np.uint8)
    return _save(np.stack([img] * 3, -1), "paper.png", "RGB")


def kraft(n=256):
    a = pnoise(n, n, 120.0, 120.0, 51)
    fib = pnoise(n, n, 200.0, 20.0, 52)
    lum = np.clip(0.92 + 0.04 * a + 0.03 * fib, 0, 1)
    img = (lum * 255).astype(np.uint8)
    return _save(np.stack([img] * 3, -1), "kraft.png", "RGB")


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


MAKERS = dict(brick=brick, mortar=mortar, glass=glass, iron=iron, paper=paper, kraft=kraft, shadow=shadow,
              rshadow=rshadow)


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
