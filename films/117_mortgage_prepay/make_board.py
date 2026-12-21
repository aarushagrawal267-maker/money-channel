"""The board of this film: THE STAIRWELL WALL. A tall unfinished wall of fresh drywall in a house being built, seen
face on under one work light: gypsum board sheets (8 ft x 4 ft, hung sideways, joints staggered by 4 ft), the
seams taped and mudded with joint compound and sanded, the screw heads along the studs (16 in apart) dabbed with
mud, a few carpenter's pencil marks and a faint blue chalk line. The board is drawn to the same scale as the tape
measure in scene.py (450 world px a foot), so the screw rows really are 16 in apart next to the tape.

Writes (once; --force redoes it) into assets/prep/:
  wall.png    seamless 2048 px tile of the wall (scene.py draws it TILE = 7200 world px wide: 128 image px a foot)
  crepe.png   painter's tape crepe (RGBA, 512 x 128, seamless in x: dark and light crinkles, alpha = strength)
  speck.png   spray speckle (RGBA 512, seamless; alpha = how early a speck lands, for the stencil spray)
  grain.png   carpenter's pencil grain on paper (RGBA 512, seamless; alpha = where the graphite skips)

    python3 films/117_mortgage_prepay/make_board.py [--force]
"""
import pathlib
import sys

import numpy as np
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"
N = 2048                      # wall tile, image px
TILE = 7200.0                 # world px one tile spans (16 ft: 450 world px a foot)
PX_FT = 450.0                 # world px a foot (the tape measure uses the same scale)
IPF = N * PX_FT / TILE        # image px a foot (128)


def pnoise(h, w, sy, sx, seed):
    """Periodic (tileable) noise, unit std: sy / sx = cut-off in cycles across the tile (anisotropic)."""
    rng = np.random.default_rng(seed)
    n = rng.standard_normal((h, w))
    fy = np.fft.fftfreq(h)[:, None] * h / sy
    fx = np.fft.fftfreq(w)[None, :] * w / sx
    out = np.real(np.fft.ifft2(np.fft.fft2(n) * np.exp(-(fx ** 2 + fy ** 2))))
    return ((out - out.mean()) / (out.std() + 1e-9)).astype(np.float32)


def blur(a, r):
    """Gaussian blur of a 2-D array, periodic (FFT)."""
    h, w = a.shape
    fy, fx = np.fft.fftfreq(h)[:, None], np.fft.fftfreq(w)[None, :]
    g = np.exp(-2 * (np.pi * r) ** 2 * (fx ** 2 + fy ** 2))
    return np.real(np.fft.ifft2(np.fft.fft2(a) * g)).astype(np.float32)


def smooth(e0, e1, x):
    t = np.clip((x - e0) / (e1 - e0), 0, 1)
    return t * t * (3 - 2 * t)


def _save(img, name, mode="RGB"):
    PREP.mkdir(parents=True, exist_ok=True)
    out = PREP / name
    tmp = out.with_suffix(".tmp.png")
    Image.fromarray(img, mode).save(tmp)
    tmp.replace(out)                                   # atomic: render workers may call make() at once
    return out


def pdist(a, b, n):
    """Periodic distance between coordinates a and b on a ring of n."""
    d = np.abs(a - b) % n
    return np.minimum(d, n - d)


# ------------------------------------------------------------------ the wall
def make_wall():
    n = N
    rng = np.random.default_rng(117)
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    sheet_h, sheet_w = 4 * IPF, 8 * IPF                # 512 x 1024 image px
    row = (yy // sheet_h).astype(np.int32)
    # face paper: light warm grey, each sheet its own tone, soft mottling and fine fibres
    base = np.array([212, 209, 201], np.float32)
    tone = np.zeros((n, n), np.float32)
    for r in range(4):
        off = (r % 2) * sheet_w / 2
        for k in range(2):
            x0 = (off + k * sheet_w) % n
            inside = (row == r) & (((xx - x0) % n) < sheet_w)
            tone[inside] = rng.uniform(-0.012, 0.012)
    mott = 0.012 * pnoise(n, n, 6, 6, 1) + 0.008 * pnoise(n, n, 30, 30, 2)
    fib = 0.010 * pnoise(n, n, 400, 140, 3) + 0.006 * pnoise(n, n, 900, 900, 4)
    lum = 1 + tone + mott + fib
    img = base * lum[..., None]
    # paper edges at the joints (a faint darker line where two sheets meet), drawn before the mud covers most of it
    seam_y = np.min(np.stack([pdist(yy, r * sheet_h, n) for r in range(4)]), axis=0)
    joints = []
    for r in range(4):
        off = (r % 2) * sheet_w / 2
        joints += [(r, (off + k * sheet_w) % n) for k in range(2)]
    butt = np.full((n, n), 1e9, np.float32)
    for r, x0 in joints:
        m = row == r
        butt[m] = np.minimum(butt[m], pdist(xx[m], x0, n))
    img *= (1 - 0.12 * np.exp(-(np.minimum(seam_y, butt) / 1.2) ** 2))[..., None]
    # joint compound over every seam: a little whiter and flatter than the paper, feathered wide and sanded smooth
    edge = 5.0 * pnoise(n, n, 6, 6, 5) + 2.0 * pnoise(n, n, 24, 24, 6)
    mud_h = 1 - smooth(0.16 * IPF, 0.62 * IPF, seam_y + edge)          # ~12 in band on the tapered edges
    mud_b = 1 - smooth(0.22 * IPF, 0.95 * IPF, butt + edge * 1.4)       # wider and fainter on the butt joints
    mud = np.maximum(mud_h, 0.8 * mud_b)
    # screw heads along the studs (16 in), every 12 in down each sheet, each dabbed with mud
    stud = 16 / 12 * IPF
    dab = np.zeros((n, n), np.float32)
    ring = np.zeros((n, n), np.float32)
    for j in range(int(round(n / stud))):
        sx = j * stud
        for r in range(4):
            for s in (0.33, 1.33, 2.33, 3.33):
                sy = r * sheet_h + s * IPF + rng.uniform(-3, 3)
                cx_, cy_ = sx + rng.uniform(-2.5, 2.5), sy
                rad = rng.uniform(8, 11)
                d = np.sqrt(pdist(xx, cx_, n) ** 2 + (pdist(yy, cy_, n) * rng.uniform(0.8, 1.2)) ** 2)
                local = d < 30
                dab[local] = np.maximum(dab[local], 0.75 * (1 - smooth(0.4, 1.3, d[local] / rad)))
                ring[local] = np.maximum(ring[local], np.exp(-((d[local] - 1.6) / 0.9) ** 2) * 0.35)
    mud = np.maximum(mud, dab)
    swirl = 0.5 + 0.5 * np.sin((xx * 0.21 + yy * 0.05 + 9 * pnoise(n, n, 20, 20, 7)))
    mud_col = np.array([229, 227, 221], np.float32)[None, None, :] * (1 + 0.006 * pnoise(n, n, 50, 50, 8) - 0.006 * swirl)[..., None]
    img = img * (1 - 0.85 * mud[..., None]) + mud_col * (0.85 * mud[..., None])
    img *= (1 - 0.18 * ring * (1 - 0.6 * dab))[..., None]                      # the screw dimple shows a little
    # the paper tape under the mud on the flat seams: two faint parallel edges
    tape_e = np.exp(-((seam_y - 0.085 * IPF) / 0.9) ** 2)
    img *= (1 - 0.045 * tape_e * mud_h)[..., None]
    # sanding haze round the mud
    haze = blur(mud, 14) - mud * 0.8
    img += np.array([4, 4, 3], np.float32) * np.clip(haze, 0, 1)[..., None]
    # a faint blue chalk line (one per tile, slightly off level), and carpenter's pencil marks
    y_ch = 0.62 * n
    dch = np.abs(yy - (y_ch + 0.004 * xx))
    chalk = np.exp(-(dch / 1.3) ** 2) * (0.25 + 0.75 * np.clip(0.5 + 0.5 * pnoise(n, n, 300, 80, 9), 0, 1))
    img = img * (1 - 0.35 * chalk[..., None]) + np.array([70, 110, 190], np.float32) * (0.35 * chalk[..., None])
    pen = np.zeros((n, n), np.float32)
    for _ in range(7):
        x0, y0 = rng.uniform(0, n, 2)
        kind = rng.choice([0, 2])
        segs = []
        if kind == 0:                                  # a short level mark
            L = rng.uniform(25, 70)
            segs = [((x0, y0), (x0 + L, y0 + rng.uniform(-1, 1)))]
        elif kind == 1:                                # an X
            L = rng.uniform(8, 14)
            segs = [((x0 - L, y0 - L), (x0 + L, y0 + L)), ((x0 - L, y0 + L), (x0 + L, y0 - L))]
        else:                                          # a crow's foot (v)
            L = rng.uniform(8, 13)
            segs = [((x0 - L, y0 - L), (x0, y0)), ((x0, y0), (x0 + L, y0 - L))]
        for (ax, ay), (bx, by) in segs:
            for s in np.linspace(0, 1, int(np.hypot(bx - ax, by - ay) * 2) + 2):
                px, py = ax + (bx - ax) * s, ay + (by - ay) * s
                pen[int(py) % n, int(px) % n] = 1.0
    pen = np.clip(blur(pen, 0.55) * 2.2, 0, 1)
    img = img * (1 - 0.30 * pen[..., None]) + np.array([86, 86, 92], np.float32) * (0.30 * pen[..., None])
    # a few scuffs
    sc = np.clip(pnoise(n, n, 10, 25, 10) - 2.6, 0, None)
    img *= (1 - 0.05 * sc)[..., None]
    return _save(img.clip(0, 255).astype(np.uint8), "wall.png")


# ------------------------------------------------------------------ small textures
def make_crepe(w=512, h=128):
    """Painter's tape crepe: fine wrinkles across the tape (short, wavy, mostly vertical), light and dark."""
    rng = np.random.default_rng(31)
    a = pnoise(h, w, 2.5, 90, 1) * 0.7 + pnoise(h, w, 8, 160, 2) * 0.5
    fine = pnoise(h, w, 30, 200, 3) * 0.35
    v = a + fine
    v = (v - v.mean()) / (v.std() + 1e-9)
    rgb = np.where(v[..., None] > 0, 255, 0).astype(np.uint8) * np.ones((1, 1, 3), np.uint8)
    alpha = np.clip(np.abs(v) * 70, 0, 150).astype(np.uint8)
    out = np.dstack([rgb, alpha[..., None]])
    return _save(out, "crepe.png", "RGBA")


def make_speck(n=512):
    """Spray speckle: alpha is the time order in which droplets land (low first), with a fine droplet grain."""
    rng = np.random.default_rng(41)
    drop = rng.random((n, n)).astype(np.float32)
    big = blur((rng.random((n, n)) > 0.985).astype(np.float32), 1.2) * 6
    order = np.clip(0.55 * drop + 0.45 * (0.5 + 0.18 * pnoise(n, n, 40, 40, 2)) - 0.25 * big, 0, 1)
    out = np.zeros((n, n, 4), np.uint8)
    out[..., 3] = (order * 255).astype(np.uint8)
    return _save(out, "speck.png", "RGBA")


def make_grain(n=512):
    """Pencil grain: graphite skips over the paper's tooth (alpha = how much is knocked out)."""
    tooth = pnoise(n, n, 160, 160, 51) + 0.6 * pnoise(n, n, 60, 220, 52)
    k = np.clip((tooth - 0.2) * 0.9, 0, 1)
    out = np.zeros((n, n, 4), np.uint8)
    out[..., 3] = (k * 255).astype(np.uint8)
    return _save(out, "grain.png", "RGBA")


def make(force=False):
    jobs = {"wall.png": make_wall, "crepe.png": make_crepe, "speck.png": make_speck, "grain.png": make_grain}
    out = []
    for name, fn in jobs.items():
        p = PREP / name
        out.append(p if (p.exists() and not force) else fn())
    return out


if __name__ == "__main__":
    only = [a for a in sys.argv[1:] if not a.startswith("--")]
    if only:
        for name in only:
            print(globals()["make_" + name]())
    else:
        for p in make(force="--force" in sys.argv):
            print(p)
