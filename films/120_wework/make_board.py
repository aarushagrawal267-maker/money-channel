"""The board of this film: THE TOWER AT NIGHT. The glass curtain wall of an office tower, seen face on from across the
street at night: a grid of dark vision-glass panes in aluminium mullions, one floor every 200 world px, one bay every
160, with an opaque spandrel band at each floor slab. The glass reflects the city faintly (soft warm and cool points
of other buildings' windows, a little different in every pane, because no two panes are quite flat); a few panes
have their blinds down; a very few offices are dimly lit far back. The windows are the film's pixels: scene.py
lights them (lit.png) to spell figures and draw bars.

Writes (once; --force redoes it) into assets/prep/:
  facade.png   seamless tile, 32 bays x 25 floors (5120 x 5000 world px), 0.5 image px per world px
  lit.png      8 lit-office interiors side by side (luminance; scene.py tints them), one per vision pane, 1 px/world
  vinyl.png    banner vinyl / fabric (RGBA 512, seamless; alpha = strength)

    python3 films/120_wework/make_board.py [--force]
"""
import pathlib
import sys

import numpy as np
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

# ---- the grid (world px). scene.py imports these.
BW = 160.0                    # bay width (one window column)
FLH = 200.0                   # floor-to-floor height (one window row)
MW = 14.0                     # mullion width
SP = 44.0                     # spandrel band at the bottom of each floor
TOP = 3.0                     # transom line at the top of the vision glass
NX, NY = 32, 25               # bays / floors in one tile
TILE_W, TILE_H = NX * BW, NY * FLH   # 5120 x 5000
K = 0.5                       # image px per world px in facade.png
VIS_W = BW - MW               # vision glass of one window: 146 x 153
VIS_H = FLH - SP - TOP
SPR = 1.0                     # lit.png: image px per world px
N_LIT = 8


def vision(i, j):
    """World rect (x0, y0, x1, y1) of the vision glass of window (i, j)."""
    x0 = i * BW + MW / 2
    y0 = j * FLH + TOP
    return x0, y0, x0 + VIS_W, y0 + VIS_H


def pnoise(h, w, sy, sx, seed):
    """Periodic (tileable) noise, unit std: sy / sx = cut-off in cycles across the tile (anisotropic)."""
    rng = np.random.default_rng(seed)
    n = rng.standard_normal((h, w))
    fy = np.fft.fftfreq(h)[:, None] * h / sy
    fx = np.fft.fftfreq(w)[None, :] * w / sx
    out = np.real(np.fft.ifft2(np.fft.fft2(n) * np.exp(-(fx ** 2 + fy ** 2))))
    return ((out - out.mean()) / (out.std() + 1e-9)).astype(np.float32)


def blur(a, r):
    h, w = a.shape[:2]
    fy, fx = np.fft.fftfreq(h)[:, None], np.fft.fftfreq(w)[None, :]
    g = np.exp(-2 * (np.pi * r) ** 2 * (fx ** 2 + fy ** 2))
    if a.ndim == 3:
        return np.stack([np.real(np.fft.ifft2(np.fft.fft2(a[..., k]) * g)) for k in range(a.shape[2])], -1).astype(np.float32)
    return np.real(np.fft.ifft2(np.fft.fft2(a) * g)).astype(np.float32)


def _save(img, name, mode="RGB"):
    PREP.mkdir(parents=True, exist_ok=True)
    out = PREP / name
    tmp = out.with_suffix(".tmp.png")
    Image.fromarray(img, mode).save(tmp)
    tmp.replace(out)                                   # atomic: render workers may call make() at once
    return out


# ------------------------------------------------------------------ the curtain wall
def make_facade():
    W, H = int(TILE_W * K), int(TILE_H * K)            # 2560 x 2500
    bw, fh = BW * K, FLH * K                           # 80 x 100 px
    mw, sp, top = MW * K, SP * K, TOP * K
    rng = np.random.default_rng(120)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    bay = (xx // bw).astype(np.int32)
    flo = (yy // fh).astype(np.int32)
    u = xx - bay * bw                                  # px across the bay
    v = yy - flo * fh                                  # px down the floor

    # the city reflected in the glass: soft points of other buildings' windows + broad sky / building masses
    refl = np.zeros((H, W, 3), np.float32)
    pts = np.zeros((H, W), np.float32)
    n_pts = 1500
    px, py = rng.integers(0, W, n_pts), rng.integers(0, H, n_pts)
    pts[py, px] = rng.uniform(0.4, 1.0, n_pts) ** 2
    warm = blur(pts, 3.2) * 1500
    pts2 = np.zeros((H, W), np.float32)
    px, py = rng.integers(0, W, 900), rng.integers(0, H, 900)
    pts2[py, px] = rng.uniform(0.3, 1.0, 900) ** 2
    cool = blur(pts2, 3.5) * 1300
    # a neighbouring tower reflected: rows of its lit windows, smeared, in a few broad bands
    nb = np.zeros((H, W), np.float32)
    for _ in range(140):
        cx_, cy_ = rng.integers(0, W), rng.integers(0, H)
        ln = rng.integers(6, 40)
        xs_ = (cx_ + np.arange(ln) * 7) % W
        nb[cy_, xs_] = rng.uniform(0.2, 0.9)
    band = 0.5 + 0.5 * np.tanh(2.0 * pnoise(H, W, 2, 2, 5))
    warm += blur(nb, 2.2) * 700 * band
    mass = 0.5 + 0.5 * np.tanh(1.3 * pnoise(H, W, 3, 8, 3))      # dark building masses vs sky in the reflection
    refl += warm[..., None] * np.array([1.0, 0.72, 0.42]) * (0.35 + 0.65 * mass[..., None])
    refl += cool[..., None] * np.array([0.55, 0.70, 1.0]) * 0.6
    refl += (1 - mass[..., None]) * np.array([8.0, 12.0, 20.0])   # a little sky glow between the masses
    refl += np.clip(pnoise(H, W, 1.5, 1.5, 6), 0, None)[..., None] * np.array([5.0, 6.0, 9.0])   # broad street glow
    refl += blur(np.clip(pnoise(H, W, 2, 30, 4), 0, None), 2.0)[..., None] * np.array([3.0, 4.0, 7.0])  # vertical streaks

    # every pane shows the reflection a little displaced (no two panes are flat) and a little brighter or darker
    img = np.zeros((H, W, 3), np.float32)
    base = np.array([12, 15, 23], np.float32)
    for j in range(NY):
        for i in range(NX):
            x0, x1 = int(round(i * bw)), int(round((i + 1) * bw))
            y0, y1 = int(round(j * fh)), int(round((j + 1) * fh))
            dx, dy = rng.integers(-9, 10), rng.integers(-6, 7)
            ys = (np.arange(y0, y1) + dy) % H
            xs = (np.arange(x0, x1) + dx) % W
            pane = refl[np.ix_(ys, xs)]
            k = rng.uniform(0.75, 1.18)
            tint = base * rng.uniform(0.9, 1.1) + np.array([0, 0, rng.uniform(-2, 3)])
            img[y0:y1, x0:x1] = tint + pane * k
            vv = np.arange(y1 - y0, dtype=np.float32)[:, None] / fh
            img[y0:y1, x0:x1] *= (1.04 - 0.10 * vv)[..., None]          # each pane a touch lighter at the top
            r = rng.random()
            vy0 = int(round(y0 + top)); vy1 = int(round(y1 - sp))
            if r < 0.10:                                                   # blinds down to some depth
                d = int((vy1 - vy0) * rng.uniform(0.2, 0.95))
                sl = (np.arange(d) % 3 == 0).astype(np.float32)[:, None, None]
                img[vy0:vy0 + d, x0:x1] = img[vy0:vy0 + d, x0:x1] * 0.7 + np.array([12, 13, 16]) * (1 - 0.3 * sl)
            elif r < 0.125:                                                # a dim office far back
                g = rng.uniform(6, 16)
                img[vy0:vy1, x0:x1] += np.array([g, g * 0.82, g * 0.55])
            elif r < 0.142:                                                # a desk lamp left on
                cx_, cy_ = rng.uniform(x0 + 15, x1 - 15), rng.uniform(vy0 + 0.55 * (vy1 - vy0), vy1 - 8)
                d2 = (xx[vy0:vy1, x0:x1] - cx_) ** 2 + (yy[vy0:vy1, x0:x1] - cy_) ** 2
                img[vy0:vy1, x0:x1] += np.exp(-d2 / 90.0)[..., None] * np.array([80, 60, 30])
    img += pnoise(H, W, 400, 400, 9)[..., None] * 1.6                       # fine grain in the glass

    # mullions (vertical) with a lit left edge and a dark right edge
    mull = (u < mw / 2) | (u > bw - mw / 2)
    mcol = np.array([40, 46, 56], np.float32) * (1 + 0.06 * pnoise(H, W, 1, 40, 11))[..., None]
    img = np.where(mull[..., None], mcol, img)
    e1 = np.abs(u - (bw - mw / 2)) < 0.8
    e2 = np.abs(u - mw / 2) < 0.8
    img = np.where(e1[..., None], np.array([78, 86, 98], np.float32), img)
    img = np.where(e2[..., None], np.array([16, 18, 24], np.float32), img)
    # spandrel band at each slab: opaque panel, brushed, lit top edge (transom), dark bottom edge
    span = v >= fh - sp
    scol = np.array([25, 29, 37], np.float32) * (1 + 0.05 * pnoise(H, W, 300, 2, 12) + 0.03 * pnoise(H, W, 6, 6, 13))[..., None]
    img = np.where(span[..., None], scol, img)
    img = np.where((np.abs(v - (fh - sp)) < 1.0)[..., None], np.array([70, 76, 90], np.float32), img)
    img = np.where((v < top)[..., None], np.array([18, 20, 27], np.float32), img)
    img = np.where((np.abs(v - (fh - 1.0)) < 0.8)[..., None] & ~mull[..., None], np.array([14, 16, 21], np.float32), img)
    # mullion caps cross the spandrel slightly brighter
    img = np.where((mull & span)[..., None], np.array([48, 54, 66], np.float32), img)
    return _save(img.clip(0, 255).astype(np.uint8), "facade.png")


# ------------------------------------------------------------------ lit offices (one sprite per vision pane)
def make_lit():
    w, h = int(VIS_W * SPR), int(VIS_H * SPR)          # 146 x 153
    rng = np.random.default_rng(7)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    v = yy / h
    sprites = []
    for n in range(N_LIT):
        lum = np.zeros((h, w), np.float32)
        lum += np.interp(v, [0.0, 0.16, 0.2, 0.6, 0.64, 1.0], [1.0, 0.98, 0.92, 0.84, 0.74, 0.66])
        # ceiling light rows (a near one and a far one, a touch of perspective)
        for yl, wl, k in ((0.05 + 0.03 * rng.random(), 2.4, 0.18), (0.13 + 0.02 * rng.random(), 1.4, 0.10)):
            lum += k * np.exp(-((yy - yl * h) / wl) ** 2)
        # a far column or doorway in the back wall
        if rng.random() < 0.6:
            cx_ = rng.uniform(0.15, 0.85) * w
            cwid = rng.uniform(6, 14)
            lum -= 0.06 * ((np.abs(xx - cx_) < cwid) & (v > 0.2) & (v < 0.64))
        # desks: a long desk line, monitors on it, chair backs in front
        yd = rng.uniform(0.6, 0.66) * h
        lum -= 0.16 * ((yy > yd) & (yy < yd + 4))
        x = rng.uniform(4, 18)
        while x < w - 10:
            mw_, mh_ = rng.uniform(14, 22), rng.uniform(11, 16)
            if rng.random() < 0.8:
                lum -= 0.18 * ((xx > x) & (xx < x + mw_) & (yy > yd - mh_) & (yy < yd - 1))
                lum += 0.06 * ((xx > x + 2) & (xx < x + mw_ - 2) & (yy > yd - mh_ + 2) & (yy < yd - 3))
            x += mw_ + rng.uniform(10, 26)
        x = rng.uniform(0, 20)
        while x < w - 8:
            cw_, ch_ = rng.uniform(13, 18), rng.uniform(16, 24)
            if rng.random() < 0.65:
                cy0 = yd + rng.uniform(6, 14)
                d = ((xx - (x + cw_ / 2)) / (cw_ / 2)) ** 2 + ((yy - (cy0 + ch_ * 0.35)) / (ch_ / 2)) ** 2
                lum -= 0.16 * (d < 1)
            x += cw_ + rng.uniform(14, 34)
        if rng.random() < 0.35:                                            # a plant
            px_ = rng.uniform(0.1, 0.9) * w
            d = ((xx - px_) / 11) ** 2 + ((yy - (yd - 10)) / 16) ** 2
            lum -= 0.14 * (d < 1)
        lum += 0.04 * np.clip(1 - np.abs((xx - yy * 0.6) - rng.uniform(0, w)) / 30, 0, 1)   # a glass sheen
        lum = blur(lum, 0.5)
        sprites.append(np.clip(lum, 0, 1))
    atlas = np.concatenate(sprites, axis=1)
    rgb = (atlas * 255).astype(np.uint8)
    return _save(np.dstack([rgb, rgb, rgb]), "lit.png")


def make_vinyl(n=512):
    """Banner vinyl: a fine scrim weave plus soft creases (alpha = how much is darkened)."""
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    weave = 0.5 + 0.25 * np.sin(xx * np.pi / 2) * np.sin(yy * np.pi / 2)
    crease = np.clip(pnoise(n, n, 3, 14, 51), 0, None) * 0.6
    k = np.clip(0.18 * weave + 0.25 * crease + 0.06 * pnoise(n, n, 80, 80, 52), 0, 1)
    out = np.zeros((n, n, 4), np.uint8)
    out[..., 3] = (k * 255).astype(np.uint8)
    return _save(out, "vinyl.png", "RGBA")


def make(force=False):
    jobs = {"facade.png": make_facade, "lit.png": make_lit, "vinyl.png": make_vinyl}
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
