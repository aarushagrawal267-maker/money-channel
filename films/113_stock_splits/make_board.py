"""The board of this film: THE BROKER'S WINDOW AT NIGHT. A tall old leaded window seen from inside after dark:
diamond quarries of thick, dark antique glass (smoke, umber, a little olive and wine) held in grey lead cames with
soldered joints, the faint orange of a street lamp somewhere behind it glowing through in soft patches. The glass
has seeds (small bubbles) and cord (wavy streaks). Everything else (the gold-leaf sign-writing, the lit panes, the
company window, the roundel) is drawn by scene.py.

Writes (once; --force redoes it) into assets/prep/:
  quarry.png   a seamless 2048 px tile of the dark leaded window (scene.py draws it 4096 world px wide: one quarry is
               682.7 x 1024 world px, the lead 30 world px)
  amber.png    lit amber cathedral glass, a seamless 1024 px tile (the panes that stand for shares)
  opal.png     milky opalescent glass (banners, the table's cells)
  green.png    lit green cathedral glass (same value, the dividend roundel, the business)
  smoke.png    lit grey smoke glass (what is NOT the measure)
  sheen.png    RGBA: the ripples, seeds and a few highlights of clear glass, laid over the photo window

    python3 films/113_stock_splits/make_board.py [--force]
"""
import math
import pathlib
import sys

import numpy as np
from PIL import Image, ImageFilter

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"
SKILL = HERE.parents[1] / ".claude" / "skills" / "cinematic-film" / "scripts"
N = 2048                     # quarry tile, image px (drawn 4096 world px: 2 world px per image px)
NX, NY = 6, 4                # quarries per tile across / down (diamond lattice periods)
LEAD = 15.0                  # lead came width, image px (30 world px)


def _noise(size, scale, seed):
    sys.path.insert(0, str(SKILL))
    from prep_assets import tile_noise
    return tile_noise(size, scale, seed)


def _save(img, name, mode="RGB"):
    PREP.mkdir(parents=True, exist_ok=True)
    out = PREP / name
    tmp = out.with_suffix(".tmp.png")
    Image.fromarray(img, mode).save(tmp)
    tmp.replace(out)                                   # atomic: render workers may call make() at once
    return out


def _seeds(n, count, rmin, rmax, seed):
    """Seeds (bubbles) in glass: a soft bright rim and a darker core, wrapped so the tile stays seamless."""
    rng = np.random.default_rng(seed)
    rim = np.zeros((n, n), np.float32)
    core = np.zeros((n, n), np.float32)
    for _ in range(count):
        x, y = rng.uniform(0, n, 2)
        r = rng.uniform(rmin, rmax)
        ex = rng.uniform(1.0, 2.6)                     # seeds are stretched along the draw of the glass
        R = int(r * ex) + 3
        xs = np.arange(int(x) - R, int(x) + R + 1)
        ys = np.arange(int(y) - R, int(y) + R + 1)
        X, Y = np.meshgrid(xs, ys)
        d = np.sqrt(((X - x) / ex) ** 2 + (Y - y) ** 2) / r
        rim_v = np.clip(1 - np.abs(d - 0.85) / 0.22, 0, 1)
        core_v = np.clip(1 - d / 0.7, 0, 1) * 0.6
        rim[np.ix_(ys % n, xs % n)] += rim_v
        core[np.ix_(ys % n, xs % n)] += core_v
    return rim.clip(0, 1), core.clip(0, 1)


def _cord(n, seed, freq=7, amp=0.5):
    """Cord: wavy streaks along the draw of the glass (vertical-ish), seamless."""
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    w = _noise(n, 3, seed) * 0.6
    phase = 2 * np.pi * (xx / n * freq) + 2.2 * w + 1.3 * _noise(n, 9, seed + 1)
    return amp * np.sin(phase) * (0.5 + 0.5 * _noise(n, 5, seed + 2))


def make_quarry():
    n = N
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    px, py = n / NX, n / NY                            # 341.3 x 512 image px per quarry
    u = xx / px + yy / py
    v = xx / px - yy / py
    grad = math.sqrt(1 / px ** 2 + 1 / py ** 2)        # |grad u| = |grad v| (1 / image px)
    du = (u - np.round(u)) / grad                      # signed distance to the nearest lead line, image px
    dv = (v - np.round(v)) / grad
    # each quarry's own glass: colour, brightness, the tilt of its cord
    iu, iv = np.floor(u), np.floor(v)
    cx = ((iu + iv + 1) * px / 2) % n                  # the quarry's centre, wrapped: a seamless id
    cy = ((iu - iv) * py / 2) % n
    qid = (np.round(cx).astype(np.int64) * 7919 + np.round(cy).astype(np.int64) * 104729) % 1000003
    h = (qid * 2654435761 % 4294967296) / 4294967296.0
    h2 = (qid * 40503 % 65536) / 65536.0
    palette = np.array([[30, 28, 28], [38, 29, 21], [29, 31, 25], [36, 25, 26], [26, 27, 30], [34, 29, 24]], np.float32)
    weights = np.array([0.30, 0.24, 0.13, 0.09, 0.12, 0.12])
    pick = np.searchsorted(np.cumsum(weights), h)
    base = palette[np.clip(pick, 0, len(palette) - 1)]
    bright = 0.88 + 0.24 * h2
    # light from behind: a street lamp's glow in soft patches (seamless), warmer where it is brighter
    glow = 0.5 + 0.5 * (0.7 * _noise(n, 2, 11) + 0.3 * _noise(n, 4, 12))
    glow = np.clip(glow, 0, 1) ** 1.6
    # inside a quarry: darker towards the lead (thick glass at the edge), cord, mottle and seeds
    edge = np.minimum(np.abs(du), np.abs(dv))
    falloff = 0.72 + 0.28 * np.clip(edge / 90.0, 0, 1)
    cord = _cord(n, 21, freq=9, amp=0.07)
    mott = 0.06 * _noise(n, 30, 31) + 0.04 * _noise(n, 90, 32)
    rim, core = _seeds(n, 1400, 1.2, 4.0, 41)
    lum = bright * falloff * (1 + cord + mott)
    img = base[..., :] * lum[..., None]
    lamp = np.array([62, 36, 14], np.float32)          # warm lamp light through the glass
    img = img + lamp[None, None, :] * (glow * falloff * (0.55 + 0.45 * h2))[..., None]
    img = img + (rim * 26)[..., None] - (core * 10)[..., None]
    # the lead: a rounded H-came, light catching its upper side; soldered joints where lines cross
    d = np.minimum(np.abs(du), np.abs(dv))
    on_u = np.abs(du) <= np.abs(dv)
    s = np.where(on_u, du, dv)                         # signed across the came
    t = np.clip(1 - d / (LEAD / 2), 0, 1)              # 1 at the centre line, 0 at the edge
    ridge = np.sqrt(np.clip(1 - (s / (LEAD / 2)) ** 2, 0, 1))
    shine = np.clip(-s / (LEAD / 2), 0, 1) * ridge
    lead = np.array([34, 34, 36], np.float32)[None, None, :] * (0.7 + 0.5 * ridge[..., None]) + \
        np.array([70, 66, 58], np.float32)[None, None, :] * (shine ** 2.5)[..., None]
    lead = lead * (0.92 + 0.08 * _noise(n, 120, 51))[..., None]
    joint = np.sqrt((np.abs(du) / 1.0) ** 2 + (np.abs(dv) / 1.0) ** 2)
    jm = np.clip(1 - joint / (LEAD * 1.05), 0, 1)
    solder = np.array([96, 92, 84], np.float32)[None, None, :] * (0.55 + 0.45 * jm[..., None])
    a_lead = np.clip((LEAD / 2 + 0.8 - d) / 1.6, 0, 1)  # antialiased edge
    shadow = np.clip(1 - (d - LEAD / 2) / 7.0, 0, 1) * (d > LEAD / 2)
    img = img * (1 - 0.35 * shadow[..., None])
    img = img * (1 - a_lead[..., None]) + lead * a_lead[..., None]
    a_j = np.clip((LEAD * 1.05 - joint) / 2.0, 0, 1)
    img = img * (1 - a_j[..., None]) + solder * a_j[..., None]
    return _save(img.clip(0, 255).astype(np.uint8), "quarry.png")


def make_glass(name, rgb, seed, swirl=0.0, n=1024, streak=0.10, mott=0.10, seeds=500):
    """A lit sheet of cathedral (or opalescent, swirl > 0) glass: mottle, cord, seeds; seamless."""
    base = np.array(rgb, np.float32)
    m = mott * (0.6 * _noise(n, 4, seed) + 0.4 * _noise(n, 14, seed + 1))
    c = _cord(n, seed + 2, freq=5, amp=streak)
    v = 1 + m + c
    img = base[None, None, :] * v[..., None]
    if swirl:
        # opalescent: milky wisps of white in the colour
        w = _noise(n, 3, seed + 3) + 0.5 * _noise(n, 8, seed + 4)
        wisp = np.clip(np.sin(3.0 * w + 1.5 * _noise(n, 6, seed + 5)), 0, 1) ** 3
        img = img * (1 - swirl * wisp[..., None]) + 255 * swirl * wisp[..., None] * 0.97
    rim, core = _seeds(n, seeds, 1.0, 3.2, seed + 6)
    img = img + (rim * 38)[..., None] - (core * 22)[..., None]
    return _save(img.clip(0, 255).astype(np.uint8), f"{name}.png")


def make_sheen(n=1024):
    """Clear glass laid over the photo: faint vertical ripples, seeds, a few long highlights (RGBA, mostly clear)."""
    c = _cord(n, 71, freq=6, amp=1.0)
    rim, core = _seeds(n, 260, 1.0, 3.0, 72)
    a = 0.05 * np.clip(c, 0, 1) + 0.35 * rim + 0.12 * core
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    streak = np.clip(np.sin(2 * np.pi * (xx + 0.35 * yy) / n * 2 + 1.0), 0, 1) ** 18 * 0.10
    a = np.clip(a + streak, 0, 0.6)
    rgb = np.full((n, n, 3), 255, np.float32)
    rgb[..., 2] = 250
    out = np.dstack([rgb, a * 255]).clip(0, 255).astype(np.uint8)
    return _save(out, "sheen.png", "RGBA")


def make(force=False):
    jobs = {
        "quarry.png": make_quarry,
        "amber.png": lambda: make_glass("amber", (236, 150, 46), 101),
        "opal.png": lambda: make_glass("opal", (228, 214, 186), 121, swirl=0.35, streak=0.04, mott=0.05, seeds=260),
        "green.png": lambda: make_glass("green", (64, 168, 98), 141),
        "smoke.png": lambda: make_glass("smoke", (150, 146, 150), 161, streak=0.06, mott=0.06),
        "sheen.png": make_sheen,
    }
    out = []
    for name, fn in jobs.items():
        p = PREP / name
        out.append(p if (p.exists() and not force) else fn())
    return out


if __name__ == "__main__":
    for p in make(force="--force" in sys.argv):
        print(p)
