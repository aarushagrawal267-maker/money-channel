"""The textures of this film: THE BILLBOARD. A roadside billboard at night on a tall timber tower above a dark valley.
scene.py draws the sky, the billboard, its tower, the notices and every word; this file makes the textures they sit on
(tiled with drawImageRect, never an image shader) and the crowd in the valley.

Writes (once; --force redoes it) into assets/prep/:
  wood.png   weathered, sun-greyed timber, grain running down (the tower's legs, walers and braces).
             512 px = 1024 world px, seamless.
  ply.png    exterior plywood, tan, wide soft grain bands and a few knots (the notice boards).
             1024 px = 2048 world px, seamless.
  paper.png  billposter paper (alpha = fibre mottling to darken white paper a little). 512 px = 1024 world px, seamless.
  field.png  the dark hillside at night: rough grass, very dark blue-green. 1024 px = 2048 world px, seamless.
  crowd.png  the valley behind the billboard (RGBA, not tiled): tens of thousands of tiny standing figures in
             moonlight, rows receding to the horizon (figure height grows linearly with the distance below the
             horizon, as on a ground plane). CROWD_W x CROWD_H world px at 2 world px per pixel. An illustration,
             not a count. The scene fades it in with the moon.

    python3 films/129_online_income_ads/make_board.py [--force] [name ...]
"""
import pathlib
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

WOOD_W = 1024.0          # world px of one wood tile
PLY_W = 2048.0           # world px of one plywood tile
PAPER_W = 1024.0         # world px of one paper tile
FIELD_W = 2048.0         # world px of one field tile
CROWD_W, CROWD_H = 14000.0, 2700.0   # world px of the crowd band (x centred on 0, y from the horizon down)
CROWD_K = 2.0            # world px per crowd.png pixel
CROWD_FRONT_H = 420.0    # world px: a figure's height in the front row (2700 below the horizon)


def pnoise(h, w, sy, sx, seed):
    """Periodic (tileable) noise, unit std: sy / sx = cut-off in cycles across the tile (anisotropic)."""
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


def make_wood(n=512):
    """Sun-greyed timber: long grain streaks down the board, checks (dark cracks), a soft tonal drift."""
    streak = pnoise(n, n, 1.2, 70.0, 31) * 0.6 + pnoise(n, n, 3.0, 160.0, 32) * 0.35
    fibre = pnoise(n, n, 18.0, 240.0, 33) * 0.25
    cloud = pnoise(n, n, 2.0, 2.0, 34) * 0.5
    v = streak + fibre + cloud * 0.6
    rng = np.random.default_rng(35)
    cracks = np.zeros((n, n), np.float32)
    for _ in range(14):
        x = rng.uniform(0, n)
        y0 = rng.uniform(0, n)
        ln = rng.uniform(40, 160)
        for k in range(int(ln)):
            yy = int(y0 + k) % n
            xx = int(x + 1.5 * np.sin(k / 9.0)) % n
            cracks[yy, xx] = 1.0
            cracks[yy, (xx + 1) % n] = 0.5
    cracks = np.asarray(Image.fromarray((cracks * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.7)), np.float32) / 255
    base = np.array([96.0, 90.0, 82.0])
    img = base[None, None, :] + v[..., None] * np.array([14.0, 13.0, 12.0])[None, None, :]
    img *= (1 - 0.65 * cracks[..., None])
    return _save(np.clip(img, 0, 255).astype(np.uint8), "wood.png")


def make_ply(n=1024):
    """Exterior plywood: wide wavy grain bands (rotary-cut veneer), fine fibre, a few dark knots and patches."""
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    warp = pnoise(n, n, 2.0, 3.0, 41) * 18.0 + pnoise(n, n, 6.0, 8.0, 42) * 5.0
    bands = np.sin(2 * np.pi * (xx + warp) / (n / 9.0)) * 0.5 + np.sin(2 * np.pi * (xx * 2 + warp * 1.7) / (n / 9.0)) * 0.2
    fibre = pnoise(n, n, 6.0, 260.0, 43) * 0.35
    cloud = pnoise(n, n, 2.5, 2.5, 44) * 0.55
    v = bands * 0.55 + fibre + cloud
    rng = np.random.default_rng(45)
    knots = np.zeros((n, n), np.float32)
    for _ in range(7):
        cx, cy = rng.uniform(0, n, 2)
        rx, ry = rng.uniform(8, 20), rng.uniform(20, 45)
        dx = (xx - cx + n / 2) % n - n / 2
        dy = (yy - cy + n / 2) % n - n / 2
        knots = np.maximum(knots, np.exp(-((dx / rx) ** 2 + (dy / ry) ** 2)))
    base = np.array([168.0, 136.0, 96.0])
    img = base[None, None, :] + v[..., None] * np.array([16.0, 14.0, 11.0])[None, None, :]
    img *= (1 - 0.45 * knots[..., None])
    return _save(np.clip(img, 0, 255).astype(np.uint8), "ply.png")


def make_paper(n=512):
    """Billposter paper: alpha = fibre mottle (drawn black over white paper, a few percent)."""
    m = pnoise(n, n, 60.0, 60.0, 51) * 0.5 + pnoise(n, n, 8.0, 8.0, 52) * 0.6 + pnoise(n, n, 160.0, 160.0, 53) * 0.3
    a = np.clip(0.5 + 0.22 * m, 0, 1) * 70
    img = np.zeros((n, n, 4), np.uint8)
    img[..., 3] = np.clip(a, 0, 255).astype(np.uint8)
    return _save(img, "paper.png", "RGBA")


def make_field(n=1024):
    """Rough grass at night: short vertical blades (anisotropic noise), clumps, very dark blue-green."""
    blades = pnoise(n, n, 160.0, 420.0, 61) * 0.5 + pnoise(n, n, 50.0, 260.0, 62) * 0.4
    clumps = pnoise(n, n, 6.0, 6.0, 63) * 0.6 + pnoise(n, n, 20.0, 20.0, 64) * 0.3
    v = blades + clumps
    base = np.array([16.0, 22.0, 24.0])
    img = base[None, None, :] + v[..., None] * np.array([4.0, 6.0, 6.0])[None, None, :]
    return _save(np.clip(img, 0, 255).astype(np.uint8), "field.png")


def make_crowd():
    """Rows of standing figures on a ground plane seen from a little above: a row d world px below the horizon holds
    figures k*d tall, spaced in proportion. Each figure: head, shoulders and body, dark, with a cold moonlit rim from
    the upper right. A thin mist near the horizon. RGBA (alpha = figures + mist)."""
    W, H = int(CROWD_W / CROWD_K), int(CROWD_H / CROWD_K)
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(img)
    rng = np.random.default_rng(73)
    k = CROWD_FRONT_H / CROWD_H                        # figure height per world px below the horizon
    rows = []
    d = 40.0
    while d < CROWD_H + 200:
        rows.append(d)
        d *= 1.045
    for d in rows:                                     # back rows first (front rows overlap them)
        h = k * d / CROWD_K                            # figure height, px
        if h < 1.2:
            continue
        gap = h * rng.uniform(0.42, 0.5)
        x = rng.uniform(0, gap)
        while x < W:
            hh = h * rng.uniform(0.86, 1.1)
            yb = d / CROWD_K + rng.uniform(-0.15, 0.15) * h          # feet
            xc = x + rng.uniform(-0.18, 0.18) * gap
            tone = rng.uniform(0.0, 1.0)
            body = (int(14 + 10 * tone), int(18 + 11 * tone), int(26 + 12 * tone), 255)
            rim = (int(118 + 40 * tone), int(136 + 40 * tone), int(166 + 36 * tone), 255)
            if hh < 5:
                dr.rectangle([xc - hh * 0.14, yb - hh, xc + hh * 0.14, yb], fill=body)
                if hh > 2.2:
                    dr.point((xc + hh * 0.1, yb - hh), fill=rim)
            else:
                hr = hh * 0.11                                       # head radius
                sw = hh * rng.uniform(0.15, 0.19)                    # half shoulder width
                top = yb - hh
                # body: shoulders to feet (slightly narrower at the feet), drawn as a polygon
                poly = [(xc - sw, top + 2.3 * hr), (xc + sw, top + 2.3 * hr), (xc + sw * 0.72, yb), (xc - sw * 0.72, yb)]
                # rim first (offset up-right), then the dark body over it
                off = max(0.6, hh * 0.02)
                dr.ellipse([xc - hr + off, top - off * 0.6, xc + hr + off, top + 2 * hr - off * 0.6], fill=rim)
                dr.polygon([(px + off, py - off * 0.6) for px, py in poly], fill=rim)
                dr.ellipse([xc - hr, top, xc + hr, top + 2 * hr], fill=body)
                dr.polygon(poly, fill=body)
                dr.rounded_rectangle([xc - sw, top + 2.05 * hr, xc + sw, top + 3.4 * hr], radius=max(1, int(sw * 0.6)), fill=body)
            x += gap * rng.uniform(0.85, 1.15)
    a = np.asarray(img).astype(np.float32)
    # mist near the horizon: blend the figures toward a cold haze and add a faint glow band
    yy = np.arange(H, dtype=np.float32)[:, None]
    mist = np.exp(-yy / (0.16 * H))
    haze = np.array([70.0, 84.0, 108.0])
    a[..., :3] = a[..., :3] * (1 - 0.65 * mist[..., None]) + haze * 0.65 * mist[..., None]
    glow = 60 * np.exp(-yy / (0.06 * H))
    a[..., 3] = np.maximum(a[..., 3], np.broadcast_to(glow, a[..., 3].shape))
    a[..., :3] = np.where(a[..., 3:4] > 0, a[..., :3], haze)
    return _save(np.clip(a, 0, 255).astype(np.uint8), "crowd.png", "RGBA")


MAKERS = {"wood": make_wood, "ply": make_ply, "paper": make_paper, "field": make_field, "crowd": make_crowd}


def make(force=False, names=None):
    for name, fn in MAKERS.items():
        if names and name not in names:
            continue
        if force or not (PREP / f"{name}.png").exists():
            print("writing", fn())


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    make("--force" in sys.argv, args or None)
