"""The board of this film: THE LOG YARD AT DUSK. The back wall of a timber yard, built as a crib of old creosoted
bridge timbers laid on their sides (each timber 512 world px tall, butt joints staggered, long checks along the
grain, spike heads bleeding rust, silvered where the weather got at them). A steel log rack stands against it.

Writes (once; --force redoes it) into assets/prep/:
  wall.png       seamless 2048 px tile of the timber wall (scene.py draws it TILE = 5120 world px: 10 timbers a tile)
  fresh_N.png    the END of a freshly bucked log (RGBA 1024, N = 0..5): bark ring, cream sapwood, warm heartwood,
                 growth rings around an off-centre pith, saw scores, one or two checks (the ten biggest companies)
  old_N.png      the end of a log cut weeks ago (RGBA 384, N = 0..7): greyed, more checks (the other 490)
  shadow.png     soft dark disc (RGBA 128) laid under every log: the dark crevices between logs in the pile
  speckle.png    overspray (RGBA 512, seamless; alpha = paint dots)
  bark.png       a log's side seen side-on (RGB 1024 x 256, seamless in x): long bark ridges along the log
  fibre.png      paper fibre for the tally sheet (RGBA 512, seamless)
  chips.png      chipped machine paint and rust for the yellow steel (RGBA 512, seamless; rgb = rust, alpha = chip)

    python3 films/119_sp500_top10/make_board.py [--force] [name ...]
"""
import math
import pathlib
import sys

import numpy as np
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"
N = 2048                      # wall tile, image px
TILE = 5120.0                 # world px one tile spans
ROWS = 10                     # timbers per tile height: 512 world px each
N_FRESH, N_OLD = 6, 8


def pnoise(h, w, sy, sx, seed):
    """Periodic (tileable) noise, unit std: sy / sx = cut-off in cycles across the tile (anisotropic)."""
    rng = np.random.default_rng(seed)
    n = rng.standard_normal((h, w))
    fy = np.fft.fftfreq(h)[:, None] * h / sy
    fx = np.fft.fftfreq(w)[None, :] * w / sx
    out = np.real(np.fft.ifft2(np.fft.fft2(n) * np.exp(-(fx ** 2 + fy ** 2))))
    return ((out - out.mean()) / (out.std() + 1e-9)).astype(np.float32)


def blur(a, r):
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


# ------------------------------------------------------------------ the timber wall
def make_wall():
    n = N
    rng = np.random.default_rng(119)
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    rh = n / ROWS                                      # 204.8 image px per timber
    row = np.floor(yy / rh).astype(np.int32)
    v = (yy - row * rh) / rh                           # 0 at a timber's top edge, 1 at its bottom
    base = np.array([60, 47, 38], np.float32)          # old creosote, browned
    tone = np.zeros((n, n), np.float32)
    silver = np.zeros((n, n), np.float32)
    joint_d = np.full((n, n), 1e9, np.float32)
    for r in range(ROWS):
        m = row == r
        # two or three timbers per row, butt joints staggered, each its own tone and weathering
        k = rng.integers(2, 4)
        cuts = np.sort(rng.uniform(0, n, k))
        xr = xx[m]
        seg = np.searchsorted(cuts, xr) % k
        tones = rng.uniform(-0.10, 0.10, k)
        silv = rng.uniform(0.0, 0.55, k)
        tone[m] = tones[seg]
        silver[m] = silv[seg]
        for cx_ in cuts:
            d = np.abs(xr - cx_)
            d = np.minimum(d, n - d)
            joint_d[m] = np.minimum(joint_d[m], d)
    # grain along the timbers (x), a little wavy; broad weathering mottle
    grain = 0.05 * pnoise(n, n, 90, 3, 1) + 0.03 * pnoise(n, n, 300, 10, 2) + 0.02 * pnoise(n, n, 600, 40, 3)
    mott = 0.025 * pnoise(n, n, 6, 6, 4) + 0.025 * pnoise(n, n, 20, 14, 5)
    # weathered timber: the soft early wood wears away and the hard grain stands up in ridges, lit from above
    hgt = pnoise(n, n, 160, 2.5, 21) + 0.5 * pnoise(n, n, 420, 6, 22)
    relief = np.roll(hgt, 1, axis=0) - np.roll(hgt, -1, axis=0)
    grain += 0.05 * relief
    wsil = np.clip(silver * (0.6 + 0.8 * pnoise(n, n, 10, 5, 6)), 0, 1)
    lum = 1 + tone + grain + mott
    img = base[None, None, :] * lum[..., None]
    grey = np.array([104, 100, 94], np.float32) * (1 + 0.6 * grain + mott)[..., None]
    img = img * (1 - 0.5 * wsil[..., None]) + grey * (0.5 * wsil[..., None])
    # creosote bleed: darker glossy patches, a faint cool sheen on them
    creo = np.clip(pnoise(n, n, 16, 8, 7) - 1.0, 0, None)
    img *= (1 - 0.22 * np.clip(creo, 0, 1))[..., None]
    img += np.array([6, 9, 14], np.float32) * np.clip(creo * pnoise(n, n, 60, 8, 8), 0, 1)[..., None]
    # each timber is rounded at its arrises: lit along the top edge, shaded along the bottom; a dark gap between rows
    prof = 1 + 0.30 * np.exp(-((v - 0.04) / 0.035) ** 2) + 0.06 * smooth(0.3, 0.0, v) - 0.22 * smooth(0.72, 1.0, v) - 0.05 * smooth(0.0, 0.08, 0.08 - v)
    gap = np.exp(-((v * rh) / 2.2) ** 2) + np.exp(-(((1 - v) * rh) / 2.6) ** 2)
    img *= prof[..., None]
    img *= (1 - 0.8 * np.clip(gap, 0, 1))[..., None]
    # long checks (shrinkage cracks) running along the grain
    checks = np.zeros((n, n), np.float32)
    for _ in range(70):
        r = rng.integers(0, ROWS)
        y0 = r * rh + rng.uniform(0.15, 0.85) * rh
        x0 = rng.uniform(0, n)
        L = rng.uniform(80, 520)
        wd = rng.uniform(0.7, 2.0)
        xs = np.arange(int(L))
        ys = y0 + np.cumsum(rng.normal(0, 0.25, len(xs)))
        for xi, yi in zip(xs, ys):
            X = int((x0 + xi) % n)
            taper = math.sin(math.pi * xi / L) ** 0.6
            w_ = wd * taper
            for dy in range(-3, 4):
                Y = int(yi) + dy
                if 0 <= Y < n:
                    checks[Y, X] = max(checks[Y, X], float(np.exp(-((Y - yi) / max(0.35, w_)) ** 2)) * taper)
    img *= (1 - 0.75 * np.clip(checks, 0, 1))[..., None]
    # the butt joints: a dark gap with end grain either side
    img *= (1 - 0.85 * np.exp(-(joint_d / 1.8) ** 2) + 0.08 * np.exp(-((joint_d - 4) / 2.5) ** 2))[..., None]
    # spike heads with rust bleeding down the timber below them
    rust = np.zeros((n, n), np.float32)
    heads = np.zeros((n, n), np.float32)
    for _ in range(16):
        r = rng.integers(0, ROWS)
        hx = rng.uniform(0, n)
        hy = r * rh + rng.uniform(0.3, 0.55) * rh
        dx = np.minimum(np.abs(xx - hx), n - np.abs(xx - hx))
        dy = yy - hy
        sq = np.maximum(np.abs(dx), np.abs(dy))
        heads = np.maximum(heads, 1 - smooth(5, 7, sq))
        streak = np.exp(-(dx / (5 + 0.03 * np.clip(dy, 0, None))) ** 2) * np.exp(-np.clip(dy, 0, None) / rng.uniform(50, 140)) * (dy > -4)
        rust = np.maximum(rust, streak * rng.uniform(0.5, 0.9))
    rust *= np.clip(0.7 + 0.5 * pnoise(n, n, 40, 120, 9), 0, 1.2)
    img = img * (1 - 0.6 * rust[..., None]) + np.array([118, 58, 26], np.float32) * (0.6 * rust[..., None])
    hd = np.array([70, 62, 58], np.float32) * (1 + 0.3 * pnoise(n, n, 200, 200, 10))[..., None]
    img = img * (1 - heads[..., None]) + hd * heads[..., None]
    return _save(img.clip(0, 255).astype(np.uint8), "wall.png")


# ------------------------------------------------------------------ log ends
def _angular(rng, th, k, amp):
    """Smooth periodic noise around the circle."""
    out = np.zeros_like(th)
    for j in range(1, k + 1):
        out += rng.normal(0, amp / j) * np.cos(j * th + rng.uniform(0, 2 * np.pi))
    return out


def log_end(size, seed, fresh=True):
    rng = np.random.default_rng(seed)
    s = size
    yy, xx = np.mgrid[0:s, 0:s].astype(np.float32)
    c = s / 2
    R = s * 0.47
    X, Y = xx - c, yy - c
    th = np.arctan2(Y, X)
    r = np.sqrt(X ** 2 + Y ** 2)
    # outline: a slightly irregular round; a bark ring of varying thickness
    R_out = R * (1 + _angular(rng, th, 6, 0.016))
    bark_t = R * (0.085 + 0.02 * np.cos(th * 3 + rng.uniform(0, 6)) + _angular(rng, th, 14, 0.014))
    R_w = R_out - bark_t
    # pith off centre; rings measured from it, a little wavy
    px, py = rng.uniform(-0.10, 0.10, 2) * R
    Xp, Yp = xx - c - px, yy - c - py
    thp = np.arctan2(Yp, Xp)
    rp = np.sqrt(Xp ** 2 + Yp ** 2)
    reach = np.maximum(R_w - (px * np.cos(thp) + py * np.sin(thp)), R * 0.3)
    u = np.clip(rp / reach * (1 + _angular(rng, thp, 9, 0.018)), 0, 1.3)
    # rings: wide near the pith, narrow at the bark, each width a little random
    n_r = int(rng.uniform(30, 46))
    w_ = rng.lognormal(0, 0.28, n_r) * np.linspace(1.7, 0.55, n_r)
    edges = np.concatenate([[0], np.cumsum(w_)]) / w_.sum()
    ph = np.interp(u, edges, np.arange(n_r + 1))
    fr = ph - np.floor(ph)
    late = smooth(0.66, 0.84, fr) * (1 - smooth(0.93, 1.0, fr))          # latewood band, sharp outer edge
    k_heart = n_r * rng.uniform(0.55, 0.8)
    heart = 1 - smooth(k_heart - 0.5, k_heart + 0.5, ph)
    if fresh:
        sap_c = np.array([240, 222, 184], np.float32) + rng.uniform(-8, 4, 3)
        heart_c = np.array([222, 160, 100], np.float32) + np.array([1.0, 1.15, 1.3]) * rng.uniform(-22, 10)
        late_k = rng.uniform(0.15, 0.2)
    else:
        sap_c = np.array([188, 176, 156], np.float32)
        heart_c = np.array([168, 134, 102], np.float32)
        late_k = 0.13
    col = sap_c[None, None, :] * (1 - heart[..., None]) + heart_c[None, None, :] * heart[..., None]
    lum = 1 - late_k * late * (0.8 + 0.4 * heart)
    # a slightly darker band at the heartwood boundary
    lum -= 0.06 * np.exp(-((ph - k_heart) / 0.8) ** 2)
    # saw scores: shallow arcs from the bar's passes, and faint rays
    a = rng.uniform(0, np.pi)
    v = X * math.cos(a) + Y * math.sin(a)
    w2 = -X * math.sin(a) + Y * math.cos(a)
    lum += 0.03 * np.sin((v + 0.0009 * w2 ** 2 / (s / 1024)) / (s * 0.011)) * (0.6 + 0.4 * np.sin(v / (s * 0.07)))
    rays = np.sin(thp * rng.integers(70, 110) + 3 * _angular(rng, thp, 4, 1.0))
    lum += 0.012 * np.clip(rays - 0.7, 0, 1) * 3
    mott = pnoise(s, s, 14, 14, seed + 1)
    lum += (0.025 if fresh else 0.05) * mott
    if not fresh:                                       # weathered: grey stain creeping in from the rim
        lum -= 0.10 * smooth(0.6, 1.0, u)
    col = col * lum[..., None]
    # drying checks: V-shaped cracks running in from the bark, widest at the rim
    n_chk = rng.integers(0, 2) if fresh else rng.integers(2, 5)
    for _ in range(n_chk):
        phi = rng.uniform(-np.pi, np.pi)
        L = rng.uniform(0.18, 0.32) if fresh else rng.uniform(0.25, 0.55)
        dth = np.angle(np.exp(1j * (thp - phi - 0.04 * np.sin(u * 23))))
        depth = np.clip((u - (1 - L)) / L, 0, 1)           # 0 at the crack's tip, 1 at the rim
        half = (0.004 + 0.022 * depth ** 1.3) * (1.0 if not fresh else 0.7)
        k = (np.abs(dth) < half) * (u > 1 - L)
        kk = blur(k.astype(np.float32), 0.6 * s / 1024 + 0.3)
        col *= (1 - 0.7 * np.clip(kk, 0, 1))[..., None]
        col += (np.array([30, 18, 10], np.float32) * np.clip(kk, 0, 1)[..., None]) * 0.0
    # pith: a small dark dot
    col *= (1 - 0.5 * np.exp(-(rp / (R * 0.022)) ** 2))[..., None]
    # cambium and inner bark: a darker line at the wood's edge, then a pale band
    dw = r - R_w
    col *= (1 - 0.40 * np.exp(-((dw + R * 0.006) / (R * 0.008)) ** 2))[..., None]
    inner = np.exp(-((dw - R * 0.012) / (R * 0.010)) ** 2)
    col = col * (1 - 0.55 * inner[..., None]) + np.array([190, 140, 96], np.float32) * (0.55 * inner[..., None])
    # bark: dark, fissured plates
    fis = np.sin(th * rng.integers(22, 36) + 4 * _angular(rng, th, 8, 1.0)) * 0.5 + 0.5
    plates = pnoise(s, s, 40, 40, seed + 2)
    bark_c = np.array([78, 58, 42], np.float32) if fresh else np.array([84, 74, 62], np.float32)
    bk = bark_c[None, None, :] * (0.62 + 0.40 * fis ** 1.5 + 0.18 * plates)[..., None]
    in_bark = smooth(-1.0, 1.0, dw - R * 0.024)
    col = col * (1 - in_bark[..., None]) + bk * in_bark[..., None]
    # light: a touch brighter upper left; the rim falls off into the pile's shadow
    col *= (1 + 0.06 * (-(X + Y) / (2 * R)))[..., None]
    col *= (1 - 0.32 * smooth(0.92, 1.0, r / R_out))[..., None]
    alpha = 1 - smooth(-1.2, 1.2, r - R_out)
    return np.dstack([col.clip(0, 255), alpha * 255]).astype(np.uint8)


def make_logs():
    paths = []
    for i in range(N_FRESH):
        paths.append(_save(log_end(1024, 1190 + i, True), f"fresh_{i}.png", "RGBA"))
    for i in range(N_OLD):
        paths.append(_save(log_end(384, 1290 + i, False), f"old_{i}.png", "RGBA"))
    return paths[0]


def make_shadow(s=128):
    yy, xx = np.mgrid[0:s, 0:s].astype(np.float32)
    r = np.sqrt((xx - s / 2) ** 2 + (yy - s / 2) ** 2) / (s / 2)
    a = np.clip(1 - smooth(0.62, 1.0, r), 0, 1) ** 1.4
    out = np.zeros((s, s, 4), np.uint8)
    out[..., 3] = (a * 255).astype(np.uint8)
    return _save(out, "shadow.png", "RGBA")


# ------------------------------------------------------------------ small textures
def make_speckle(n=512):
    """Overspray: fine paint dots, denser in clumps (alpha = paint)."""
    rng = np.random.default_rng(31)
    dots = (rng.random((n, n)) > 0.985).astype(np.float32)
    dots += (rng.random((n, n)) > 0.996).astype(np.float32) * 1.5
    d = blur(dots, 0.7) * 4
    clump = np.clip(0.55 + 0.45 * pnoise(n, n, 24, 24, 32), 0, 1)
    a = np.clip(d * clump, 0, 1)
    out = np.zeros((n, n, 4), np.uint8)
    out[..., :3] = 255
    out[..., 3] = (a * 255).astype(np.uint8)
    return _save(out, "speckle.png", "RGBA")


def make_bark(w=1024, h=256):
    """A log's side, seen side on: long bark plates and fissures running along the log (x), seamless in x."""
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    ridge = np.sin(yy * 0.16 + 4.0 * pnoise(h, w, 10, 3, 41)) * 0.5 + 0.5
    plates = pnoise(h, w, 30, 5, 42)
    breaks = np.clip(pnoise(h, w, 14, 18, 45) - 0.3, 0, None)          # plates broken across
    lum = 0.55 + 0.55 * ridge ** 2.2 + 0.10 * plates + 0.06 * pnoise(h, w, 60, 40, 43) - 0.25 * np.clip(breaks, 0, 1) * ridge
    fiss = np.clip(pnoise(h, w, 50, 3, 44) - 0.8, 0, None)
    lum *= 1 - 0.55 * np.clip(fiss, 0, 1)
    base = np.array([86, 66, 50], np.float32)
    img = base[None, None, :] * lum[..., None]
    return _save(img.clip(0, 255).astype(np.uint8), "bark.png")


def make_fibre(n=512):
    """Paper: soft cloud, short fibres in both tones; rgb white/black, alpha = strength."""
    cloud = 0.6 * pnoise(n, n, 18, 18, 11)
    fib = pnoise(n, n, 200, 40, 12) * 0.5 + pnoise(n, n, 40, 200, 13) * 0.5
    v = cloud + 0.7 * fib
    v = (v - v.mean()) / (v.std() + 1e-9)
    rgb = np.where(v[..., None] > 0, 255, 0).astype(np.uint8) * np.ones((1, 1, 3), np.uint8)
    alpha = np.clip(np.abs(v) * 26, 0, 70).astype(np.uint8)
    return _save(np.dstack([rgb, alpha[..., None]]), "fibre.png", "RGBA")


def make_chips(n=512):
    """Machine-yellow paint worn through to rust: rgb = rust, alpha = where the paint has gone."""
    chip = np.clip((pnoise(n, n, 40, 40, 51) + 0.6 * pnoise(n, n, 120, 120, 52)) - 1.55, 0, None)
    a = np.clip(chip * 3, 0, 1)
    rust = np.array([112, 60, 30], np.float32) * (0.8 + 0.3 * pnoise(n, n, 80, 80, 53))[..., None]
    out = np.dstack([rust.clip(0, 255), a * 255]).astype(np.uint8)
    return _save(out, "chips.png", "RGBA")


def make(force=False):
    jobs = {"wall.png": make_wall, f"old_{N_OLD - 1}.png": make_logs, "shadow.png": make_shadow,
            "speckle.png": make_speckle, "bark.png": make_bark, "fibre.png": make_fibre, "chips.png": make_chips}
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
