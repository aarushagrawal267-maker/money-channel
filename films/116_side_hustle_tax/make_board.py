"""The board of this film: THE BAKER'S BENCH AT NIGHT. A home baker's bench seen straight from above under one warm
pendant lamp: long-grain maple butcher block (strips glued side by side, each its own tone, fine wavy grain, a few
mineral streaks), worn by knives, with flour dusted over it in soft clouds and swept streaks. Everything else (the
pies and their tins, the cocoa lettering, kraft tags, the recipe card, the pastry strip, bakery boxes, the drawing of
Schedule SE) is drawn by scene.py from the images made here.

Writes (once; --force redoes it) into assets/prep/:
  bench.png    seamless 2048 px tile of the bench (scene.py draws it 4096 world px wide: 2 world px per image px)
  pie.png      a cherry lattice pie seen from above (RGBA, 2048 px; the crust's scalloped edge at r = 0.95 of the
               half-width; the pie is lit from the top left, like the lamp)
  tin.png      the empty pie tin under it (RGBA, 2048 px: lip, sloped wall, the bottom with baked-on juice and crumbs)
  dough.png    rolled raw pastry, seamless in x (1024 x 256)
  crust.png    baked pastry (a lattice strip), seamless in x (1024 x 256)
  kraft.png    kraft tag paper (512, seamless)
  carton.png   white bakery-box board (512, seamless)
  card.png     a cream index card's paper (512, seamless)
  powder.png   the powder mask for dusted lettering (512, seamless; alpha = how early a speck settles)

    python3 films/116_side_hustle_tax/make_board.py [--force]
"""
import pathlib
import sys

import numpy as np
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"
N = 2048                      # bench tile, image px (drawn TILE world px)
TILE = 4096.0
PIE_N = 2048                  # pie / tin images, px
PIE_R = 1000.0                # px from the centre to the tin's outer edge
CRUST_R = 0.95                # crust edge (fraction of PIE_R)
FILL_R = 0.79                 # where the filling meets the crust rim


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


# ------------------------------------------------------------------ the bench
def make_bench():
    n = N
    rng = np.random.default_rng(116)
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    # strips (glued maple staves) running top to bottom; widths sum to the tile so it tiles in x
    widths = []
    while sum(widths) < n - 300:
        widths.append(int(rng.uniform(150, 260)))
    widths.append(n - sum(widths))
    edges = np.cumsum([0] + widths)
    strip = np.zeros((n, n), np.int32)
    for k in range(len(widths)):
        strip[:, edges[k]:edges[k + 1]] = k
    tones = [np.array([224, 198, 160], np.float32) * rng.uniform(0.94, 1.04) * np.array(
        [1.0, rng.uniform(0.98, 1.01), rng.uniform(0.95, 1.02)], np.float32) for _ in widths]
    base = np.stack([tones[k] for k in range(len(widths))])[strip]
    # edge grain: fine, nearly straight late-wood lines along each strip, each strip its own spacing and phase
    warp = 3.0 * pnoise(n, n, 3, 6, 1) + 1.2 * pnoise(n, n, 12, 20, 13)
    period = np.array([rng.uniform(7, 13) for _ in widths], np.float32)[strip]
    phase = np.array([rng.uniform(0, 100) for _ in widths], np.float32)[strip]
    frac = ((xx + warp + phase) / period) % 1.0
    late = np.exp(-((frac - 0.82) / 0.07) ** 2)
    lamp = 0.5 + 0.5 * np.tanh(pnoise(n, n, 4, 200, 2))       # how strongly each line shows, varying along it
    grain = -0.07 * late * (0.4 + 0.6 * lamp) + 0.012 * pnoise(n, n, 10, 500, 3)
    figure = 0.025 * pnoise(n, n, 2, 40, 4) + 0.015 * pnoise(n, n, 8, 120, 5)
    lum = 1 + grain + figure
    img = base * lum[..., None]
    # mineral streaks (grey-brown, along the grain) in a few strips
    streak = np.clip(pnoise(n, n, 3, 90, 6) - 2.0, 0, None) * 0.5
    img = img * (1 - 0.25 * streak[..., None]) + np.array([120, 96, 80], np.float32) * 0.25 * streak[..., None]
    # glue lines between the strips
    for e in edges[:-1]:
        d = np.abs(((xx - e + n / 2) % n) - n / 2)
        img *= (1 - 0.28 * np.exp(-(d / 1.3) ** 2))[..., None]
        img += np.array([255, 240, 210], np.float32) * (0.05 * np.exp(-((d - 2.5) / 1.2) ** 2))[..., None]
    # knife marks: short fine light scratches (cut fibres) and a few darker ones
    sc = np.zeros((n, n), np.float32)
    for _ in range(900):
        x0, y0 = rng.uniform(0, n, 2)
        ang = rng.uniform(0, np.pi)
        ln = rng.uniform(15, 120)
        sgn = 1.0 if rng.random() < 0.8 else -0.7
        for s in np.linspace(0, ln, int(ln * 1.5)):
            sc[int(y0 + s * np.sin(ang)) % n, int(x0 + s * np.cos(ang)) % n] += sgn * rng.uniform(0.3, 0.8)
    sc = blur(sc, 0.6)
    img += np.array([40, 34, 26], np.float32) * np.clip(sc, -1.2, 1.5)[..., None] * 0.55
    # a few faint darker stains (butter, cherry juice long scrubbed)
    st = np.clip(pnoise(n, n, 5, 5, 7) - 1.7, 0, None)
    img *= (1 - 0.07 * st)[..., None]
    # flour: soft clouds made of fine powder, swept streaks, loose specks; kept light so lettering reads on top
    cloud = smooth(0.5, 2.2, pnoise(n, n, 4, 4, 8) + 0.5 * pnoise(n, n, 12, 12, 9))
    fine = 0.5 + 0.5 * np.tanh(1.5 * pnoise(n, n, 500, 500, 10))
    sweep = smooth(1.0, 2.4, pnoise(n, n, 3, 14, 11) * 0.7 + 0.6 * pnoise(n, n, 8, 8, 12))
    speck = (rng.random((n, n)) > 0.997).astype(np.float32)
    speck = blur(speck, 0.7) * 3.0
    flour = np.clip(0.55 * cloud * fine ** 1.5 + 0.22 * sweep * fine + 0.35 * speck, 0, 0.7)
    white = np.array([250, 248, 243], np.float32)
    img = img * (1 - flour[..., None]) + white * flour[..., None]
    return _save(img.clip(0, 255).astype(np.uint8), "bench.png")


# ------------------------------------------------------------------ the pie and its tin
def _polar(n=PIE_N):
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    c = n / 2 - 0.5
    dx, dy = (xx - c) / PIE_R, (yy - c) / PIE_R
    return dx, dy, np.sqrt(dx * dx + dy * dy), np.arctan2(dy, dx)


L_DIR = np.array([-0.45, -0.55, 0.70], np.float32)
L_DIR /= np.linalg.norm(L_DIR)


def _shade(H, A, gloss, shin=40.0, amb=0.46, k_diff=0.72, spec_rgb=(255, 246, 230), shadow=None, ao=None):
    gy, gx = np.gradient(H)
    nx, ny, nz = -gx, -gy, np.ones_like(H)
    nl = np.sqrt(nx * nx + ny * ny + nz * nz)
    nx, ny, nz = nx / nl, ny / nl, nz / nl
    diff = np.clip(nx * L_DIR[0] + ny * L_DIR[1] + nz * L_DIR[2], 0, 1)
    hv = L_DIR + np.array([0, 0, 1], np.float32)
    hv /= np.linalg.norm(hv)
    spec = np.clip(nx * hv[0] + ny * hv[1] + nz * hv[2], 0, 1) ** shin * gloss
    sh = 1.0 if shadow is None else shadow
    o = 1.0 if ao is None else ao
    out = A * ((amb * o + k_diff * diff * sh) * o)[..., None] + np.array(spec_rgb, np.float32) * (0.85 * spec * sh)[..., None]
    return out


def _cast_shadow(H, steps=10, step=3.0):
    """1 = lit, ~0.45 = in the shadow of something taller toward the lamp (top left)."""
    d = -L_DIR[:2] / np.linalg.norm(L_DIR[:2])            # walk toward the light in the image
    rise = L_DIR[2] / np.linalg.norm(L_DIR[:2])            # height gained per px walked toward the light
    occ = np.zeros_like(H)
    for k in range(1, steps + 1):
        sx, sy = int(round(-d[0] * k * step)), int(round(-d[1] * k * step))
        Hs = np.roll(np.roll(H, sy, 0), sx, 1)
        occ = np.maximum(occ, Hs - H - k * step * rise)
    return 1 - 0.55 * smooth(0.0, 6.0, occ)


def make_pie():
    n = PIE_N
    rng = np.random.default_rng(74)
    dx, dy, r, th = _polar(n)
    px = PIE_R                                             # px per unit
    # --- filling: cherries in syrup
    H = 4.0 * pnoise(n, n, 40, 40, 21)
    A = np.zeros((n, n, 3), np.float32) + np.array([104, 10, 22], np.float32)
    gloss = np.full((n, n), 0.9, np.float32)
    pts = []
    while len(pts) < 230:
        p = rng.uniform(-0.82, 0.82, 2)
        if np.hypot(*p) < 0.80:
            pts.append(p)
    ch = np.zeros((n, n), np.float32)
    col = np.zeros((n, n), np.float32)
    for (cx, cy) in pts:
        rc = rng.uniform(0.038, 0.058)
        x0, x1 = int((cx - rc - 0.01) * px + n / 2), int((cx + rc + 0.01) * px + n / 2) + 1
        y0, y1 = int((cy - rc - 0.01) * px + n / 2), int((cy + rc + 0.01) * px + n / 2) + 1
        x0, y0, x1, y1 = max(0, x0), max(0, y0), min(n, x1), min(n, y1)
        ddx, ddy = dx[y0:y1, x0:x1] - cx, dy[y0:y1, x0:x1] - cy
        d = np.sqrt(ddx * ddx + ddy * ddy) / rc
        dome = np.sqrt(np.clip(1 - d * d, 0, 1)) * rc * px * 0.55
        sub = ch[y0:y1, x0:x1]
        mask = dome > sub
        sub[mask] = dome[mask]
        col[y0:y1, x0:x1] = np.maximum(col[y0:y1, x0:x1], np.clip(1 - d, 0, 1) ** 0.5)
    H += ch
    cherry = np.array([168, 22, 40], np.float32)
    A = A * (1 - col[..., None]) + cherry * col[..., None]
    A *= (1 + 0.08 * pnoise(n, n, 30, 30, 22))[..., None]
    # --- lattice: two sets of strips at +-45 degrees, woven over / under
    u = (dx + dy) / np.sqrt(2)
    v = (dx - dy) / np.sqrt(2)
    sp, w = 0.235, 0.105
    i1 = np.round(v / sp)
    d1 = np.abs(v - i1 * sp)
    i2 = np.round(u / sp)
    d2 = np.abs(u - i2 * sp)
    in1 = d1 < w / 2
    in2 = d2 < w / 2
    p1 = np.sqrt(np.clip(1 - (2 * d1 / w) ** 2, 0, 1))
    p2 = np.sqrt(np.clip(1 - (2 * d2 / w) ** 2, 0, 1))
    top1 = ((i1 + i2) % 2) == 0
    # near a crossing the strip on top rises, the one under it dips
    cf1 = smooth(w * 1.25, w * 0.35, d2)                 # set-1 strip near a set-2 strip
    cf2 = smooth(w * 1.25, w * 0.35, d1)
    hs = 24.0
    blist = 0.35 * np.clip(pnoise(n, n, 35, 35, 23) - 1.3, 0, None)          # a few raised blisters
    tex = 0.7 * pnoise(n, n, 70, 70, 24) + 0.5 * pnoise(n, n, 22, 22, 30) + 4.0 * blist
    h1 = hs * (0.55 + 0.45 * p1) + np.where(top1, 11.0, -11.0) * cf1 + tex
    h2 = hs * (0.55 + 0.45 * p2) + np.where(top1, -11.0, 11.0) * cf2 + tex
    hl = np.where(in1 & in2, np.where(top1, h1, h2), np.where(in1, h1, np.where(in2, h2, -1e9)))
    pp = np.where(in1 & in2, np.where(top1, p1, p2), np.where(in1, p1, p2))
    lat = (in1 | in2) & (r < 0.86)
    hl = hl * smooth(0.87, 0.80, r) + 2 * (1 - smooth(0.87, 0.80, r))     # strip ends tuck under the rim
    edge_a = smooth(0.0, 0.18, pp)                         # 0 at the strip's edge, 1 a little in
    H = np.where(lat, np.maximum(hl, H + 2), H)
    # pastry colour: golden, browned at the edges and on the high spots, egg-wash sheen, sugar
    bake = 0.5 + 0.5 * np.tanh(1.2 * pnoise(n, n, 18, 18, 25) + 0.8 * pnoise(n, n, 70, 70, 26))
    gold = np.array([236, 184, 104], np.float32)
    brown = np.array([168, 98, 40], np.float32)
    k_b = np.clip(0.2 + 0.38 * bake + 0.5 * (1 - edge_a) ** 2 + 0.25 * blist, 0, 1)
    pastry = gold * (1 - k_b[..., None]) + brown * k_b[..., None]
    pastry *= (1 + 0.05 * pnoise(n, n, 200, 200, 27))[..., None]
    A = np.where(lat[..., None], pastry, A)
    gloss = np.where(lat, 0.32, gloss)
    sugar = (rng.random((n, n)) > 0.996) & lat
    # --- crust rim: a ring with fluted crimps, browned tips
    nfl = 30
    crimp = 0.5 + 0.5 * np.cos(nfl * th)
    r0, hw = 0.865, 0.095
    prof = np.cos(np.clip((r - r0) / hw, -1, 1) * np.pi / 2)
    prof = np.where(np.abs(r - r0) < hw, prof, 0.0)
    rim_out = CRUST_R - 0.018 * (1 - crimp)
    rim_in = 0.775
    ring = (r > rim_in) & (r < rim_out)
    hr = 44.0 * prof * (0.6 + 0.4 * crimp) + 6.0 * smooth(0.6, 1.0, crimp) * smooth(0.86, 0.93, r)
    hr += 1.0 * pnoise(n, n, 60, 60, 28) + 0.5 * pnoise(n, n, 20, 20, 35)
    # thumb presses between the flutes at the outer edge
    press = smooth(0.85, 0.0, crimp) * smooth(0.88, 0.94, r)
    hr -= 8.0 * press
    rim_blend = smooth(rim_in, rim_in + 0.035, r)
    hr = hr * rim_blend
    rim_top = ring & (hr >= H - 0.5)                       # the rim shows where it is higher than the lattice
    rim_mix = np.where(rim_top, smooth(-0.5, 3.0, hr - H), 0.0).astype(np.float32)
    H = np.where(ring, np.maximum(H, hr), H)
    k_r = np.clip(0.3 + 0.35 * bake + 0.5 * smooth(0.88, 0.95, r) * crimp + 0.15 * (1 - prof), 0, 1)
    crust = gold * (1 - k_r[..., None]) + brown * k_r[..., None]
    crust *= (1 + 0.05 * pnoise(n, n, 200, 200, 29))[..., None]
    A = crust * rim_mix[..., None] + A * (1 - rim_mix[..., None])
    gloss = np.where(rim_mix > 0.5, 0.25, gloss)
    # --- light it
    shadow = _cast_shadow(H)
    ao = np.clip(1 - 0.012 * np.clip(blur(H, 10) - H, 0, None) * 2.2, 0.55, 1)
    img = _shade(H, A, gloss, shin=28.0, shadow=shadow, ao=ao)
    img = np.where(sugar[..., None], np.array([255, 250, 236], np.float32), img)
    alpha = smooth(rim_out + 0.002, rim_out - 0.002, r)
    out = np.dstack([img.clip(0, 255), (alpha * 255)[..., None]]).astype(np.uint8)
    return _save(out, "pie.png", "RGBA")


def make_tin():
    n = PIE_N
    rng = np.random.default_rng(75)
    dx, dy, r, th = _polar(n)
    # height: flat bottom, sloped wall up to the lip, a rolled outer edge; fluted lip
    H = np.zeros((n, n), np.float32)
    wall = smooth(0.76, 0.93, r)
    H += 40.0 * wall
    flute = 0.5 + 0.5 * np.cos(56 * th)
    lip = smooth(0.93, 0.945, r) * smooth(1.0, 0.985, r)
    H += lip * (6.0 + 2.5 * flute) + 6.0 * np.exp(-((r - 0.99) / 0.008) ** 2)
    H += 0.35 * np.sin(r * 160) * (r < 0.74)                # pressed rings in the bottom
    metal = np.array([176, 176, 180], np.float32)
    A = np.zeros((n, n, 3), np.float32) + metal
    A *= (1 + 0.04 * pnoise(n, n, 60, 60, 31) + 0.025 * pnoise(n, n, 300, 300, 32))[..., None]
    # baked-on juice and crumbs on the bottom and the wall
    juice = smooth(0.9, 2.2, pnoise(n, n, 9, 9, 33) + 0.6 * pnoise(n, n, 30, 30, 34)) * (r < 0.9)
    A = A * (1 - 0.75 * juice[..., None]) + np.array([92, 18, 24], np.float32) * (0.75 * juice[..., None])
    crumbs = (rng.random((n, n)) > 0.9993) & (r < 0.88)
    crumbs = blur(crumbs.astype(np.float32), 1.6) * 9
    A = A * (1 - np.clip(crumbs, 0, 1)[..., None]) + np.array([214, 160, 92], np.float32) * np.clip(crumbs, 0, 1)[..., None]
    H += 2 * np.clip(crumbs, 0, 1)
    gloss = np.where(juice > 0.3, 0.8, 0.5).astype(np.float32)
    img = _shade(H, A, gloss, shin=30.0, amb=0.5, k_diff=0.62)
    # the bottom sits in the tin's own shade
    img *= (0.72 + 0.28 * smooth(0.5, 0.93, r))[..., None]
    alpha = smooth(1.0, 0.996, r)
    out = np.dstack([img.clip(0, 255), (alpha * 255)[..., None]]).astype(np.uint8)
    return _save(out, "tin.png", "RGBA")


# ------------------------------------------------------------------ small materials
def make_dough(w=1024, h=256):
    rng = np.random.default_rng(81)
    n = pnoise(h, w, 6, 24, 41) * 0.5 + pnoise(h, w, 20, 80, 42) * 0.3
    H = 6 * n + 2 * pnoise(h, w, 60, 240, 43)
    base = np.array([238, 214, 168], np.float32)
    A = base * (1 + 0.03 * n)[..., None]
    flour = np.clip(pnoise(h, w, 8, 30, 44) - 0.4, 0, None) * 0.25
    A = A * (1 - flour[..., None]) + np.array([250, 246, 238], np.float32) * flour[..., None]
    img = _shade(H, A, np.full((h, w), 0.15, np.float32), shin=20.0, amb=0.62, k_diff=0.5)
    sp = (rng.random((h, w)) > 0.994).astype(np.float32)
    img = img * (1 - 0.15 * sp[..., None])
    return _save(img.clip(0, 255).astype(np.uint8), "dough.png")


def make_crust(w=1024, h=256):
    """Baked pastry (a lattice strip's top): golden, browned in patches and at the edges, a little sheen."""
    rng = np.random.default_rng(83)
    n = pnoise(h, w, 6, 24, 45) * 0.5 + pnoise(h, w, 20, 80, 46) * 0.3
    blist = np.clip(pnoise(h, w, 12, 48, 47) - 1.1, 0, None)
    H = 5 * n + 6 * blist + 1.5 * pnoise(h, w, 60, 240, 48)
    bake = 0.5 + 0.5 * np.tanh(1.2 * pnoise(h, w, 5, 20, 49))
    gold = np.array([234, 178, 98], np.float32)
    brown = np.array([170, 100, 42], np.float32)
    k = np.clip(0.18 + 0.4 * bake + 0.3 * blist, 0, 1)
    A = gold * (1 - k[..., None]) + brown * k[..., None]
    img = _shade(H, A, np.full((h, w), 0.3, np.float32), shin=24.0, amb=0.55, k_diff=0.55)
    sug = (rng.random((h, w)) > 0.996).astype(np.float32)
    img = img * (1 - sug[..., None]) + np.array([255, 250, 236], np.float32) * sug[..., None]
    return _save(img.clip(0, 255).astype(np.uint8), "crust.png")


def make_kraft(n=512):
    rng = np.random.default_rng(82)
    base = np.array([196, 156, 104], np.float32)
    v = 0.05 * pnoise(n, n, 6, 6, 51) + 0.04 * pnoise(n, n, 40, 40, 52) + 0.03 * pnoise(n, n, 8, 200, 53)
    img = base * (1 + v)[..., None]
    fib = (rng.random((n, n)) > 0.992).astype(np.float32)
    img = img * (1 - 0.18 * blur(fib, 0.7)[..., None] * 3)
    return _save(img.clip(0, 255).astype(np.uint8), "kraft.png")


def make_carton(n=512):
    base = np.array([246, 243, 236], np.float32)
    v = 0.018 * pnoise(n, n, 5, 5, 61) + 0.012 * pnoise(n, n, 80, 80, 62) + 0.01 * pnoise(n, n, 6, 160, 63)
    img = base * (1 + v)[..., None]
    return _save(img.clip(0, 255).astype(np.uint8), "carton.png")


def make_card(n=512):
    base = np.array([247, 240, 222], np.float32)
    v = 0.02 * pnoise(n, n, 4, 4, 71) + 0.012 * pnoise(n, n, 120, 120, 72)
    img = base * (1 + v)[..., None]
    return _save(img.clip(0, 255).astype(np.uint8), "card.png")


def make_powder(n=512):
    """Alpha = when a speck of powder settles (0 first, 1 last): fine specks plus soft clumps, so dusted lettering
    fills in grain by grain and stays a little mottled when full."""
    rng = np.random.default_rng(91)
    a = 0.55 * rng.random((n, n)) + 0.3 * (0.5 + 0.5 * np.tanh(pnoise(n, n, 40, 40, 92))) \
        + 0.15 * (0.5 + 0.5 * np.tanh(pnoise(n, n, 10, 10, 93)))
    a = (a - a.min()) / (a.max() - a.min())
    rgba = np.zeros((n, n, 4), np.uint8)
    rgba[..., :3] = 255
    rgba[..., 3] = (a * 255).astype(np.uint8)
    return _save(rgba, "powder.png", "RGBA")


def make(force=False):
    jobs = {"bench.png": make_bench, "pie.png": make_pie, "tin.png": make_tin, "dough.png": make_dough, "crust.png": make_crust,
            "kraft.png": make_kraft, "carton.png": make_carton, "card.png": make_card, "powder.png": make_powder}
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
