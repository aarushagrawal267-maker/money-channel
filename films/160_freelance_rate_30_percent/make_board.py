"""The textures of this film: BLACKLIGHT (a freelancer's matte-black desk at night, lit by a UV lamp, from above).
scene.py draws the light, the notes, the paper, every word and stroke; this file makes the surfaces (tiled with
drawImageRect, never an image shader) and the props' sprites.

Writes (once; --force redoes it) into assets/prep/:
  desk.png     matte black desk mat (RGB, seamless): near-black with a faint cool mottle, fine grain, a few hairline
               scuffs, and lint / dust specks that fluoresce pale blue under the UV lamp. 1024 px = DESK_W world px.
  paper.png    paper fibre (L, seamless, 256 px), multiplied over notes, tags and the timesheet.
  torch.png    a UV flashlight from above (RGBA, 1024 x 256): black anodised body, knurled grip, violet lens.
  marker.png   a highlighter pen from above (RGBA, 1024 x 192): fluorescent green barrel, black cap.
  shadow.png   a soft round contact shadow (RGBA, 128 px).
  rshadow.png  a soft rounded-rect shadow (RGBA, 256 x 128) for notes, tags and slips.
  rglow.png    a soft rounded-rect glow (RGBA white, 256 x 128), tinted: the fluorescent halo round a note.

    python3 films/160_freelance_rate_30_percent/make_board.py [--force] [name ...]
"""
import math
import pathlib
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

DESK_W = 2400.0                    # world px covered by one desk.png
MAT = (14, 13, 19)                 # the mat (a hair of violet: the UV lamp's spill)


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


def desk(n=1024):
    rng = np.random.default_rng(160)
    drift = pnoise(n, n, 2.0, 2.0, 21)
    mott = pnoise(n, n, 9.0, 9.0, 22)
    fine = pnoise(n, n, 300.0, 300.0, 23)
    k = 1.0 + 0.10 * drift + 0.08 * mott + 0.10 * fine
    img = np.array(MAT, np.float32)[None, None, :] * k[..., None]
    # hairline scuffs: faint lighter strokes (seamless: drawn with wrap-around copies)
    sc = Image.new("L", (n, n), 0)
    d = ImageDraw.Draw(sc)
    for i in range(70):
        x, y = rng.uniform(0, n), rng.uniform(0, n)
        ang = rng.normal(-0.5, 0.35)
        ln = rng.uniform(20, 120)
        x1, y1 = x + ln * math.cos(ang), y + ln * math.sin(ang)
        for ox in (-n, 0, n):
            for oy in (-n, 0, n):
                d.line([x + ox, y + oy, x1 + ox, y1 + oy], fill=int(rng.integers(14, 34)), width=1)
    sc = np.asarray(sc.filter(ImageFilter.GaussianBlur(0.6)), np.float32) / 255.0
    img += sc[..., None] * np.array([60, 58, 72], np.float32)[None, None, :]
    # lint fibres and dust: they fluoresce pale blue-violet under UV (curly short strokes and dots)
    lt = Image.new("L", (n, n), 0)
    d = ImageDraw.Draw(lt)
    for i in range(46):
        x, y = rng.uniform(0, n), rng.uniform(0, n)
        pts = [(x, y)]
        a = rng.uniform(0, 2 * math.pi)
        for j in range(int(rng.integers(4, 9))):
            a += rng.normal(0, 0.7)
            x, y = x + 4 * math.cos(a), y + 4 * math.sin(a)
            pts.append((x, y))
        for ox in (-n, 0, n):
            for oy in (-n, 0, n):
                d.line([(px + ox, py + oy) for px, py in pts], fill=int(rng.integers(90, 170)), width=1)
    for i in range(420):
        x, y = rng.uniform(0, n), rng.uniform(0, n)
        r = rng.uniform(0.4, 1.3)
        for ox in (-n, 0, n):
            for oy in (-n, 0, n):
                d.ellipse([x + ox - r, y + oy - r, x + ox + r, y + oy + r], fill=int(rng.integers(50, 150)))
    lt = np.asarray(lt.filter(ImageFilter.GaussianBlur(0.5)), np.float32) / 255.0
    img = img * (1 - lt[..., None] * 0.8) + lt[..., None] * np.array([150, 160, 235], np.float32)[None, None, :] * 0.8
    return _save(np.clip(img, 0, 255).astype(np.uint8), "desk.png", "RGB")


def paper(n=256):
    a = pnoise(n, n, 60.0, 60.0, 31) * 0.5 + pnoise(n, n, 14.0, 14.0, 32) * 0.35 + pnoise(n, n, 120.0, 30.0, 33) * 0.3
    v = 232 + 10 * a
    return _save(np.clip(v, 0, 255).astype(np.uint8), "paper.png", "L")


def _aa(w, h, ss=3):
    return w * ss, h * ss


def torch(w=1024, h=256):
    """A UV flashlight lying on the desk, from above: lens to the right."""
    W, H = _aa(w, h)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    u, v = xx / W, (yy - H / 2) / (H / 2)                   # u 0..1 along, v -1..1 across
    prof = np.where(u < 0.08, 0.62, np.where(u < 0.62, 0.66, np.where(u < 0.72, 0.66 + (u - 0.62) * 2.6, 0.92)))
    inside = np.abs(v) < prof
    # cylinder shading across, a hard highlight line, knurl on the grip
    nz = np.sqrt(np.clip(1 - (v / np.maximum(prof, 1e-3)) ** 2, 0, 1))
    base = 18 + 40 * nz + 90 * np.exp(-((v / np.maximum(prof, 1e-3) + 0.45) / 0.08) ** 2)
    knurl = (u > 0.15) & (u < 0.55)
    base = np.where(knurl, base * (0.75 + 0.25 * (np.sin(xx * 0.55) > 0) * (np.sin(yy * 0.55) > 0)), base)
    ring = (np.abs(u - 0.60) < 0.006) | (np.abs(u - 0.08) < 0.004) | (np.abs(u - 0.965) < 0.006)
    base = np.where(ring, base * 0.4, base)
    rgb = np.stack([base * 0.92, base * 0.93, base * 1.05], -1)
    # the lens: violet glass seen edge-on at the head (a bright elliptic band at the very end)
    lens = (u > 0.97) & inside
    rgb = np.where(lens[..., None], np.stack([150 + 0 * u, 70 + 0 * u, 255 + 0 * u], -1), rgb)
    a = inside.astype(np.float32) * 255
    arr = np.dstack([np.clip(rgb, 0, 255), a]).astype(np.uint8)
    img = Image.fromarray(arr, "RGBA").resize((w, h), Image.LANCZOS)
    return _save(np.asarray(img), "torch.png", "RGBA")


def marker(w=1024, h=192):
    """A highlighter pen from above: green fluorescent barrel, black cap to the right, chisel tip hidden."""
    W, H = _aa(w, h)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    u, v = xx / W, (yy - H / 2) / (H / 2)
    prof = np.where(u < 0.04, 0.5 + u * 8, np.where(u < 0.70, 0.82, np.where(u < 0.72, 0.9, 0.86)))
    inside = np.abs(v) < prof
    nz = np.sqrt(np.clip(1 - (v / np.maximum(prof, 1e-3)) ** 2, 0, 1))
    hi = np.exp(-((v / np.maximum(prof, 1e-3) + 0.4) / 0.1) ** 2)
    barrel = u < 0.70
    g = np.stack([120 * nz + 50 + 120 * hi, 240 * nz + 15 + 15 * hi, 40 * nz + 10 + 120 * hi], -1)
    k = np.stack([20 + 30 * nz + 140 * hi] * 3, -1)
    rgb = np.where(barrel[..., None], g, k)
    a = inside.astype(np.float32) * 255
    arr = np.dstack([np.clip(rgb, 0, 255), a]).astype(np.uint8)
    img = Image.fromarray(arr, "RGBA").resize((w, h), Image.LANCZOS)
    return _save(np.asarray(img), "marker.png", "RGBA")


def shadow(n=128):
    yy, xx = (np.mgrid[0:n, 0:n].astype(np.float32) + 0.5) / n - 0.5
    r = np.hypot(xx, yy) / 0.5
    a = np.clip(1 - r, 0, 1) ** 1.6 * 235
    arr = np.dstack([np.zeros((n, n, 3), np.float32), a]).astype(np.uint8)
    return _save(arr, "shadow.png", "RGBA")


def rshadow(w=256, h=128):
    """A soft rounded-rect shadow (RGBA, black): drawn ~1.25x the size of a note or tag, offset down-right."""
    yy, xx = (np.mgrid[0:h, 0:w].astype(np.float32) + 0.5)
    dx = np.maximum(np.abs(xx - w / 2) - (w / 2 - 0.22 * h), 0)
    dy = np.maximum(np.abs(yy - h / 2) - (h / 2 - 0.22 * h), 0)
    d = np.hypot(dx, dy) / (0.22 * h)
    a = np.clip(1 - d, 0, 1) ** 1.8 * 220
    arr = np.dstack([np.zeros((h, w, 3), np.float32), a]).astype(np.uint8)
    return _save(arr, "rshadow.png", "RGBA")


def rglow(w=256, h=128):
    """A soft rounded-rect glow (RGBA, white), tinted when drawn: the halo of fluorescent ink round a note."""
    yy, xx = (np.mgrid[0:h, 0:w].astype(np.float32) + 0.5)
    dx = np.maximum(np.abs(xx - w / 2) - (w / 2 - 0.25 * h), 0)
    dy = np.maximum(np.abs(yy - h / 2) - (h / 2 - 0.25 * h), 0)
    d = np.hypot(dx, dy) / (0.25 * h)
    a = np.clip(1 - d, 0, 1) ** 2.2 * 255
    arr = np.dstack([np.full((h, w, 3), 255, np.float32), a]).astype(np.uint8)
    return _save(arr, "rglow.png", "RGBA")


MAKERS = dict(desk=desk, paper=paper, torch=torch, marker=marker, shadow=shadow, rshadow=rshadow, rglow=rglow)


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
