"""The surfaces of this film: THE NEON BENCH AT NIGHT (a neon sign-maker's bench seen from straight above, after
hours). scene.py draws the story (the kraft pattern sheets, the glass tubes lit and unlit, the masking-tape labels, the
props, the light); this file makes the textures, all tiled with drawImageRect (never an image shader). Nothing here
carries a word, a logo or a brand.

World geometry (world px; x right, y down): the bench runs x -5200 .. 5200 and y -9000 .. 11000; two columns of kraft
pattern sheets (centres XL = -2300, XR = +2300).

Writes (once; --force redoes it) into assets/prep/:
  bench.png    the black steel bench top, seamless: blued-black steel with brushed scratches, scorch rings where hot
               glass was set down, a few white paint flecks and rust freckles. BENCH_TILE world px per tile, RGB.
  kraft.png    kraft pattern paper (grey, seamless, 1024 px): fibre, creases and soft wrinkles, multiplied over each
               sheet's colour.
  tape.png     masking-tape crepe (grey, seamless, 256 px): multiplied over each strip of tape.
  rshadow.png  a soft rounded-rect contact shadow (RGBA, 256 x 128).

    python3 films/190_social_security_tax_cap_192300/make_board.py [--force] [name ...]
"""
import pathlib
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

XL, XR = -2300.0, 2300.0                   # the two columns of pattern sheets
BENCH_TILE = 4800.0                        # world px per bench tile
BENCH_TEX = 1920                           # texels per tile (0.4 texel per world px)


def pnoise(h, w, sy, sx, seed):
    """Periodic (tileable) noise, unit std: sy / sx = cut-off in cycles across the tile."""
    rng = np.random.default_rng(seed)
    n = rng.standard_normal((h, w))
    fy = np.fft.fftfreq(h)[:, None] * h / sy
    fx = np.fft.fftfreq(w)[None, :] * w / sx
    out = np.real(np.fft.ifft2(np.fft.fft2(n) * np.exp(-(fx ** 2 + fy ** 2))))
    return ((out - out.mean()) / (out.std() + 1e-9)).astype(np.float32)


def _wrap_blur(a, r):
    h, w = a.shape
    fy = np.fft.fftfreq(h)[:, None]
    fx = np.fft.fftfreq(w)[None, :]
    g = np.exp(-2 * (np.pi * r) ** 2 * (fx ** 2 + fy ** 2))
    return np.real(np.fft.ifft2(np.fft.fft2(a) * g)).astype(np.float32)


def _save(img, name, mode):
    PREP.mkdir(parents=True, exist_ok=True)
    out = PREP / name
    tmp = out.with_suffix(".tmp.png")
    Image.fromarray(img, mode).save(tmp)
    tmp.replace(out)                          # atomic: render workers may call make() at once
    return out


def bench():
    n = BENCH_TEX
    rng = np.random.default_rng(190)
    base = np.array((30, 31, 34), np.float32)
    img = np.ones((n, n, 3), np.float32) * base
    # brushed steel: long fine streaks along x, a second faint set at a slant
    br = pnoise(n, n, 900, 6, 1)
    br2 = pnoise(n, n, 300, 30, 2)
    img *= (1 + 0.06 * br + 0.03 * br2)[..., None]
    # slow mottling (oil, wear), a faint blue-black temper
    mot = pnoise(n, n, 4, 4, 3)
    img *= (1 + 0.08 * mot)[..., None]
    img += np.array((-1, 0, 2), np.float32) * np.clip(pnoise(n, n, 3, 3, 4), 0, None)[..., None]
    # scratches: thin bright lines at random angles (drawn on a wrapped canvas)
    sc = Image.new("L", (n, n), 0)
    d = ImageDraw.Draw(sc)
    for _ in range(260):
        x0, y0 = rng.uniform(0, n), rng.uniform(0, n)
        ang = rng.normal(0.0, 0.25) if rng.uniform() < 0.7 else rng.uniform(0, np.pi)
        ln = rng.uniform(30, 320)
        x1, y1 = x0 + np.cos(ang) * ln, y0 + np.sin(ang) * ln
        v = int(rng.uniform(40, 130))
        for dx in (-n, 0, n):
            for dy in (-n, 0, n):
                d.line([(x0 + dx, y0 + dy), (x1 + dx, y1 + dy)], fill=v, width=1)
    scr = np.asarray(sc.filter(ImageFilter.GaussianBlur(0.5)), np.float32) / 255
    img += scr[..., None] * np.array((60, 62, 66), np.float32)
    # scorch rings where hot glass was set down: a dark bloom with a thin bronze rim
    y, x = np.mgrid[0:n, 0:n].astype(np.float32)
    for _ in range(14):
        cx, cy = rng.uniform(0, n), rng.uniform(0, n)
        r = rng.uniform(25, 90)
        dxs = (x - cx + n / 2) % n - n / 2                 # signed, wrapped offsets (the tile stays seamless)
        dys = (y - cy + n / 2) % n - n / 2
        if rng.uniform() < 0.5:      # a long soft scorch streak (a tube laid down hot), no rim
            ang = rng.normal(0.0, 0.3)
            u = dxs * np.cos(ang) + dys * np.sin(ang)
            v = -dxs * np.sin(ang) + dys * np.cos(ang)
            dd = np.hypot(np.clip(np.abs(u) - r * 3, 0, None) / 2.5, v) / (r * 0.5)
            rimk = 0.0
        else:
            dd = np.hypot(dxs, dys) / r
            rimk = 0.3
        bloom = np.exp(-dd ** 2 * 1.2)
        rim = np.exp(-((dd - 1.0) / 0.08) ** 2) * rimk
        img *= (1 - 0.35 * bloom)[..., None]
        img += rim[..., None] * np.array((38, 24, 10), np.float32)
    # white paint flecks and rust freckles
    fl = np.clip(pnoise(n, n, 500, 500, 5) - 3.3, 0, 1) * 0.7
    img = img * (1 - fl[..., None]) + np.array((196, 192, 180), np.float32) * fl[..., None]
    ru = np.clip(pnoise(n, n, 200, 200, 6) - 2.6, 0, 1) * np.clip(pnoise(n, n, 6, 6, 7), 0, 1)
    img = img * (1 - 0.6 * ru[..., None]) + np.array((92, 46, 22), np.float32) * 0.6 * ru[..., None]
    img *= (1 + 0.05 * pnoise(n, n, 600, 600, 8))[..., None]
    return _save(np.clip(img, 0, 255).astype(np.uint8), "bench.png", "RGB")


def kraft(n=1024):
    """Kraft pattern paper: fibre specks, a few long creases and soft wrinkles (grey, multiplied over the colour)."""
    fib = pnoise(n, n, 420, 420, 20)
    streak = pnoise(n, n, 200, 14, 21)
    a = 0.95 + 0.035 * fib + 0.018 * streak + 0.02 * pnoise(n, n, 20, 20, 22)
    crease = np.abs(pnoise(n, n, 3, 40, 23))
    a *= 1 - 0.05 * np.exp(-(crease / 0.05) ** 2)
    a *= 1 + 0.02 * np.exp(-((crease - 0.12) / 0.06) ** 2)
    wr = np.abs(pnoise(n, n, 12, 12, 24))
    a *= 1 - 0.025 * np.exp(-(wr / 0.1) ** 2)
    dots = np.clip(pnoise(n, n, 300, 300, 25) - 2.8, 0, 1)
    a *= 1 - 0.25 * dots
    return _save(np.stack([(np.clip(a, 0, 1) * 255).astype(np.uint8)] * 3, -1), "kraft.png", "RGB")


def tape(n=256):
    """Masking-tape crepe: fine wavy crosswise ridges and a little fibre."""
    y, x = np.mgrid[0:n, 0:n].astype(np.float32)
    rid = np.sin(2 * np.pi * (x / n * 40 + 0.8 * pnoise(n, n, 6, 6, 30)))
    a = 0.95 + 0.03 * rid + 0.02 * pnoise(n, n, 120, 120, 31)
    return _save(np.stack([(np.clip(a, 0, 1) * 255).astype(np.uint8)] * 3, -1), "tape.png", "RGB")


def rshadow(w=256, h=128):
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).rounded_rectangle([w * 0.12, h * 0.2, w * 0.88, h * 0.8], radius=h * 0.1, fill=255)
    m = m.filter(ImageFilter.GaussianBlur(h * 0.12))
    img = np.zeros((h, w, 4), np.uint8)
    img[..., 3] = np.asarray(m)
    return _save(img, "rshadow.png", "RGBA")


MAKERS = dict(bench=bench, kraft=kraft, tape=tape, rshadow=rshadow)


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
