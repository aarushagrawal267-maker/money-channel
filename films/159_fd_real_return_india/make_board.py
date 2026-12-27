"""The textures of this film: STEEL ON GRANITE (an Indian kitchen counter at night, from above). scene.py draws the
light, the props' placement and every word; this file makes the surfaces (tiled with drawImageRect, never an image
shader) and the sprites. Lit from the top left (the bulb).

Writes (once; --force redoes it) into assets/prep/:
  granite.png  polished black galaxy granite (RGB, seamless): near-black stone with bronze and gold flecks, a few
               pale crystals and a slow grey mottle. 1024 px = GRANITE_W world px.
  bowl.png     a steel katori from above (RGBA, 256 px): rolled rim, the bright and dark bands of the inner wall,
               a lathe-turned bottom.
  rice.png     a heap of white rice that fills the bowl (RGBA, 256 px, same frame as bowl.png).
  riceY.png    the same heap in turmeric rice.
  thali.png    a steel plate from above (RGBA, 512 px), set dressing.
  tumbler.png  a steel tumbler from above (RGBA, 256 px), set dressing.
  shadow.png   a soft round contact shadow (RGBA, 128 px).

    python3 films/159_fd_real_return_india/make_board.py [--force] [name ...]
"""
import math
import pathlib
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

GRANITE_W = 2600.0                 # world px covered by one granite.png
STONE = (13, 13, 15)
LIGHT = np.array([-0.45, -0.55, 0.70])
LIGHT = LIGHT / np.linalg.norm(LIGHT)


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


def granite(n=1024):
    rng = np.random.default_rng(159)
    drift = pnoise(n, n, 2.0, 2.0, 11)
    mott = pnoise(n, n, 10.0, 10.0, 12)
    fine = pnoise(n, n, 260.0, 260.0, 13)
    k = 1.0 + 0.06 * drift + 0.07 * mott + 0.08 * fine
    img = np.array(STONE, np.float32)[None, None, :] * k[..., None]
    # pale grey feldspar ghosts (soft, sparse)
    pat = Image.new("L", (n, n), 0)
    d = ImageDraw.Draw(pat)
    for i in range(160):
        x, y = rng.uniform(0, n), rng.uniform(0, n)
        r = rng.uniform(3, 9)
        for ox in (-n, 0, n):
            for oy in (-n, 0, n):
                d.ellipse([x + ox - r, y + oy - r * rng.uniform(0.5, 1), x + ox + r, y + oy + r], fill=int(rng.integers(30, 80)))
    pat = np.asarray(pat.filter(ImageFilter.GaussianBlur(2.2)), np.float32) / 255.0
    img += pat[..., None] * np.array([30, 30, 34], np.float32)[None, None, :]
    # the flecks: bronze / gold enstatite that catches the light (the "galaxy"): small clusters of 2-4 px crystals
    cols = [(176, 136, 76), (214, 176, 104), (246, 214, 146), (132, 108, 72), (196, 170, 132)]
    fl = np.zeros((n, n, 3), np.float32)
    fa = np.zeros((n, n), np.float32)
    for i in range(1500):
        cx, cy = rng.uniform(0, n), rng.uniform(0, n)
        c = np.array(cols[int(rng.integers(0, len(cols)))], np.float32) * rng.uniform(0.7, 1.0)
        for j in range(int(rng.integers(1, 4))):
            x, y = int(cx + rng.normal(0, 2.0)), int(cy + rng.normal(0, 2.0))
            w_, h_ = int(rng.integers(2, 5)), int(rng.integers(1, 4))
            ys, xs = np.arange(y, y + h_) % n, np.arange(x, x + w_) % n
            a = rng.uniform(0.6, 1.0)
            fl[np.ix_(ys, xs)] = c
            fa[np.ix_(ys, xs)] = np.maximum(fa[np.ix_(ys, xs)], a)
    img = img * (1 - fa[..., None]) + fl * fa[..., None]
    return _save(np.clip(img, 0, 255).astype(np.uint8), "granite.png", "RGB")


def _grid(n, ss=3):
    N = n * ss
    yy, xx = (np.mgrid[0:N, 0:N].astype(np.float32) + 0.5) / N - 0.5          # -0.5 .. 0.5
    return N, xx, yy, np.hypot(xx, yy)


def _down(arr, n):
    return np.asarray(Image.fromarray(arr, "RGBA").resize((n, n), Image.LANCZOS))


def _steel_shade(nx, ny, nz, base=(178, 184, 192), k=40.0, amb=0.30, dif=0.45, spec=0.9):
    dot = np.clip(nx * LIGHT[0] + ny * LIGHT[1] + nz * LIGHT[2], 0, 1)
    hx, hy, hz = LIGHT[0], LIGHT[1], LIGHT[2] + 1.0
    hl = math.sqrt(hx * hx + hy * hy + hz * hz)
    hd = np.clip((nx * hx + ny * hy + nz * hz) / hl, 0, 1)
    s = hd ** k
    # a dark band: the black stone and the room reflected in the steel
    env = 0.55 + 0.45 * np.clip(0.5 + 0.9 * (nx * 0.3 - ny * 0.8), 0, 1)
    v = (amb + dif * dot) * env
    rgb = np.stack([base[i] * v + 255 * spec * s for i in range(3)], -1)
    return rgb


def bowl(n=256):
    N, xx, yy, r = _grid(n)
    R_OUT, R_RIM, R_BOT = 0.49, 0.43, 0.24
    rng = np.random.default_rng(5)
    nx = np.zeros_like(r); ny = np.zeros_like(r); nz = np.ones_like(r)
    ux, uy = xx / np.maximum(r, 1e-6), yy / np.maximum(r, 1e-6)
    # rolled rim: the normal sweeps from inward to outward across the rim
    rim = (r >= R_RIM) & (r < R_OUT)
    u = (r - R_RIM) / (R_OUT - R_RIM)                        # 0 inner edge .. 1 outer edge
    ang = (u - 0.5) * math.pi * 0.95
    nx = np.where(rim, ux * np.sin(ang), nx); ny = np.where(rim, uy * np.sin(ang), ny)
    nz = np.where(rim, np.cos(ang), nz)
    # inner wall: slopes down toward the middle (normal points inward and up)
    wall = (r >= R_BOT) & (r < R_RIM)
    w = (r - R_BOT) / (R_RIM - R_BOT)
    tilt = 0.15 + 0.75 * np.clip(w, 0, 1) ** 1.4
    nx = np.where(wall, -ux * np.sin(tilt), nx); ny = np.where(wall, -uy * np.sin(tilt), ny)
    nz = np.where(wall, np.cos(tilt), nz)
    rgb = _steel_shade(nx, ny, nz)
    # lathe rings on the bottom and the wall
    lathe = 1 + 0.05 * np.sin(r * 900) + 0.03 * np.sin(r * 2300 + 1.0)
    rgb *= lathe[..., None]
    rgb += rng.standard_normal(rgb.shape[:2])[..., None].astype(np.float32) * 2.0
    rgb = np.where((r < R_BOT)[..., None], rgb * 0.92, rgb)
    a = np.clip((R_OUT - r) * N * 0.9, 0, 1) * 255
    arr = np.dstack([np.clip(rgb, 0, 255), a]).astype(np.uint8)
    return _save(_down(arr, n), "bowl.png", "RGBA")


def _rice(n, grain, gap, name, seed):
    ss = 3
    N = n * ss
    R = 0.40 * N
    rng = np.random.default_rng(seed)
    im = Image.new("RGBA", (N, N), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c = N / 2
    d.ellipse([c - R, c - R, c + R, c + R], fill=gap + (255,))
    L_, W_ = 0.085 * N, 0.026 * N                            # one grain (long-grain rice)
    for i in range(1500):
        rr = R * math.sqrt(rng.uniform(0, 1)) * 0.98
        th = rng.uniform(0, 2 * math.pi)
        x, y = c + rr * math.cos(th), c + rr * math.sin(th)
        a = rng.uniform(0, math.pi)
        l = L_ * rng.uniform(0.75, 1.05)
        w_ = W_ * rng.uniform(0.85, 1.15)
        pts = [(x + math.cos(a) * l / 2 * math.cos(t) - math.sin(a) * w_ / 2 * math.sin(t),
                y + math.sin(a) * l / 2 * math.cos(t) + math.cos(a) * w_ / 2 * math.sin(t))
               for t in np.linspace(0, 2 * math.pi, 14, endpoint=False)]
        k = rng.uniform(0.86, 1.04)
        d.polygon(pts, fill=tuple(int(min(255, ch * k)) for ch in grain) + (255,))
    arr = np.asarray(im).astype(np.float32)
    yy, xx = (np.mgrid[0:N, 0:N].astype(np.float32) + 0.5 - c) / R
    rr = np.hypot(xx, yy)
    h = np.sqrt(np.clip(1 - rr ** 2, 0, 1))                  # the dome
    nx, ny, nz = xx * 0.55, yy * 0.55, np.maximum(h, 0.25)
    nl = np.sqrt(nx ** 2 + ny ** 2 + nz ** 2)
    dot = np.clip((nx * LIGHT[0] + ny * LIGHT[1] + nz * LIGHT[2]) / nl, 0, 1)
    shade = 0.55 + 0.55 * dot
    arr[..., :3] *= shade[..., None]
    edge = np.clip((1.0 - rr) * R * 0.08, 0, 1)
    arr[..., 3] *= edge
    arr = np.clip(arr, 0, 255).astype(np.uint8)
    out = Image.fromarray(arr, "RGBA").resize((n, n), Image.LANCZOS)
    PREP.mkdir(parents=True, exist_ok=True)
    tmp = PREP / (name + ".tmp.png")
    out.save(tmp)
    tmp.replace(PREP / (name + ".png"))
    return PREP / (name + ".png")


def rice(n=256):
    return _rice(n, (250, 246, 234), (150, 140, 122), "rice", 21)


def riceY(n=256):
    return _rice(n, (255, 196, 52), (170, 112, 10), "riceY", 22)


def thali(n=512):
    N, xx, yy, r = _grid(n, 2)
    R_OUT, R_RIM, R_FLAT = 0.495, 0.45, 0.36
    ux, uy = xx / np.maximum(r, 1e-6), yy / np.maximum(r, 1e-6)
    nx = np.zeros_like(r); ny = np.zeros_like(r); nz = np.ones_like(r)
    rim = (r >= R_RIM) & (r < R_OUT)
    u = (r - R_RIM) / (R_OUT - R_RIM)
    ang = (u - 0.5) * math.pi * 0.9
    nx = np.where(rim, ux * np.sin(ang), nx); ny = np.where(rim, uy * np.sin(ang), ny); nz = np.where(rim, np.cos(ang), nz)
    wall = (r >= R_FLAT) & (r < R_RIM)
    nx = np.where(wall, -ux * 0.45, nx); ny = np.where(wall, -uy * 0.45, ny); nz = np.where(wall, 0.89, nz)
    rgb = _steel_shade(nx, ny, nz, base=(170, 176, 184), k=60.0)
    rgb *= (1 + 0.04 * np.sin(r * 1400) + 0.02 * np.sin(r * 3100))[..., None]
    a = np.clip((R_OUT - r) * N * 0.9, 0, 1) * 255
    arr = np.dstack([np.clip(rgb, 0, 255), a]).astype(np.uint8)
    return _save(_down(arr, n), "thali.png", "RGBA")


def tumbler(n=256):
    N, xx, yy, r = _grid(n)
    R_OUT, R_IN = 0.49, 0.43
    ux, uy = xx / np.maximum(r, 1e-6), yy / np.maximum(r, 1e-6)
    lip = (r >= R_IN) & (r < R_OUT)
    u = (r - R_IN) / (R_OUT - R_IN)
    ang = (u - 0.5) * math.pi * 0.95
    nx = np.where(lip, ux * np.sin(ang), 0.0); ny = np.where(lip, uy * np.sin(ang), 0.0)
    nz = np.where(lip, np.cos(ang), 1.0)
    rgb = _steel_shade(nx, ny, nz, base=(176, 182, 190), k=50.0)
    inner = r < R_IN
    # the inside: a deep dark well with one bright reflected crescent on the far wall
    v = 0.10 + 0.75 * np.clip((xx * 0.6 + yy * 0.75) / R_IN, 0, 1) ** 3 * np.clip((r - 0.30) / 0.13, 0, 1)
    well = np.stack([150 * v + 8, 156 * v + 8, 166 * v + 10], -1)
    rgb = np.where(inner[..., None], well, rgb)
    a = np.clip((R_OUT - r) * N * 0.9, 0, 1) * 255
    arr = np.dstack([np.clip(rgb, 0, 255), a]).astype(np.uint8)
    return _save(_down(arr, n), "tumbler.png", "RGBA")


def shadow(n=128):
    """A soft round contact shadow (RGBA): black, alpha falling off; drawn a little larger than its object."""
    yy, xx = (np.mgrid[0:n, 0:n].astype(np.float32) + 0.5) / n - 0.5
    r = np.hypot(xx, yy) / 0.5
    a = np.clip(1 - r, 0, 1) ** 1.6 * 235
    arr = np.dstack([np.zeros((n, n, 3), np.float32), a]).astype(np.uint8)
    return _save(arr, "shadow.png", "RGBA")


MAKERS = dict(granite=granite, bowl=bowl, rice=rice, riceY=riceY, thali=thali, tumbler=tumbler, shadow=shadow)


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
