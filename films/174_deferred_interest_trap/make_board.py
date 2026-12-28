"""The textures of this film: THE BEAD RUG (a work rug in morning light, seen from above: a wide oatmeal wool rug,
golden and red glass beads on brass wire, white cardstock cards, birch trays). scene.py draws every object and word;
this file makes the surfaces (tiled with drawImageRect, never an image shader), the bead sprites and soft shadows.

Writes (once; --force redoes it) into assets/prep/:
  rug.png       the ground: hand-woven wool in a 2/2 basket weave, oatmeal with slubs and a little lanolin
                unevenness (RGB, seamless both ways, 1024 px = RUG_TILE world px).
  card.png      white cardstock: a fine felt-side tooth and faint fibres (RGB, seamless, 1024 px = CARD_TILE).
  birch.png     birch plywood for the trays: pale, fine straight grain with a few flecks (RGB, seamless, 1024 px).
  frost.png     frosted (acid-etched) glass: fine bright speckle (RGBA, seamless, 512 px).
  bead_gold.png / bead_red.png   one glass bead seen from above, lit from the upper left (RGBA, 192 px).
  shadow.png    a soft round contact shadow (RGBA, 128 px).
  rshadow.png   a soft rounded-rect shadow (RGBA, 256 x 128).

    python3 films/174_deferred_interest_trap/make_board.py [--force] [name ...]
"""
import pathlib
import sys

import numpy as np
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

RUG_TILE = 900.0                   # world px covered by one rug.png (1024 px)
CARD_TILE = 1500.0                 # world px covered by one card.png
BIRCH_TILE = 2200.0                # world px covered by one birch.png
FROST_TILE = 700.0                 # world px covered by one frost.png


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


def rug(n=1024):
    """Hand-woven wool, 2/2 basket weave: pairs of fat plied yarns go over and under in squares; each yarn is a soft
    rounded ridge with a twist highlight, uneven thickness (slubs) and a little fuzz; oatmeal, with darker flecks of
    undyed brown wool. Low contrast, so type on cards above it stays the loudest thing."""
    yy, xx = (np.mgrid[0:n, 0:n].astype(np.float32) + 0.5)
    k = 32                                              # yarns across the tile each way (periodic)
    px = n / k
    u = xx / px
    v = yy / px
    cell = ((np.floor(u / 2) + np.floor(v / 2)) % 2)    # 2/2 basket: which direction is on top
    fu = u % 1.0
    fv = v % 1.0
    ridge_w = np.sin(np.pi * fv) ** 0.7                 # weft yarns run along x: rounded across y
    ridge_h = np.sin(np.pi * fu) ** 0.7
    twist_w = 0.5 + 0.5 * np.sin(2 * np.pi * (u * 1.0 + fv * 0.8))
    twist_h = 0.5 + 0.5 * np.sin(2 * np.pi * (v * 1.0 + fu * 0.8))
    thick = pnoise(n, n, 1.0, 40.0, 1) * 0.5 + pnoise(n, n, 40.0, 1.0, 2) * 0.5
    top = np.where(cell > 0, ridge_w * (0.85 + 0.15 * twist_w), ridge_h * (0.85 + 0.15 * twist_h))
    fuzz = pnoise(n, n, 200.0, 200.0, 3)
    cloud = pnoise(n, n, 2.0, 2.0, 4)
    fleck = np.clip(pnoise(n, n, 90.0, 90.0, 5) - 2.3, 0, None)
    base = np.array([226, 214, 192], np.float32)       # oatmeal
    shade = 0.865 + 0.12 * top + 0.012 * thick + 0.022 * fuzz + 0.008 * cloud - 0.08 * fleck
    img = base[None, None, :] * shade[..., None]
    img[..., 2] *= 0.985
    return _save(np.clip(img, 0, 255).astype(np.uint8), "rug.png", "RGB")


def card(n=1024):
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    tooth = pnoise(n, n, 260.0, 260.0, 11)
    fib = pnoise(n, n, 90.0, 14.0, 12) * 0.5 + pnoise(n, n, 14.0, 90.0, 13) * 0.5
    cloud = pnoise(n, n, 3.0, 3.0, 14)
    base = np.array([250, 248, 242], np.float32)
    k = 1 - 0.012 * tooth + 0.008 * fib + 0.012 * cloud
    img = base * k[..., None]
    return _save(np.clip(img, 0, 255).astype(np.uint8), "card.png", "RGB")


def birch(n=1024):
    """Birch plywood face veneer: pale cream, a fine straight grain along x with slow waves, a few dark flecks."""
    yy, xx = (np.mgrid[0:n, 0:n].astype(np.float32) + 0.5) / n
    warp = pnoise(n, n, 3.0, 1.0, 21) * 0.010
    g = (yy + warp) * 90
    grain = 0.5 + 0.5 * np.sin(2 * np.pi * g + 0.8 * pnoise(n, n, 6.0, 1.5, 22))
    fine = pnoise(n, n, 160.0, 4.0, 23)
    cloud = pnoise(n, n, 2.0, 2.0, 24)
    fleck = np.clip(pnoise(n, n, 40.0, 10.0, 25) - 2.6, 0, None)
    base = np.array([226, 204, 166], np.float32)
    k = 1 - 0.045 * grain + 0.02 * fine + 0.03 * cloud - 0.25 * fleck
    img = base * k[..., None]
    return _save(np.clip(img, 0, 255).astype(np.uint8), "birch.png", "RGB")


def frost(n=512):
    sp = pnoise(n, n, 200.0, 200.0, 31)
    soft = pnoise(n, n, 12.0, 12.0, 32)
    a = np.clip(150 + 40 * sp + 20 * soft, 0, 255)
    rgb = np.clip(238 + 10 * sp[..., None] * np.ones((1, 1, 3)), 0, 255)
    arr = np.dstack([rgb, a]).astype(np.uint8)
    return _save(arr, "frost.png", "RGBA")


def bead(name, body, deep, n=192):
    """A glass bead from above, lit from the upper left: a slightly oblate ball (the wire runs left-right through
    it), the body colour deepening to the rim, light gathering inside at the lower right (glass), a sharp window
    highlight upper left, a soft rim. Alpha = the bead's outline, soft by one pixel."""
    yy, xx = (np.mgrid[0:n, 0:n].astype(np.float32) + 0.5) / n * 2 - 1        # -1..1
    rx, ry = 0.97, 0.90
    r = np.sqrt((xx / rx) ** 2 + (yy / ry) ** 2)
    inside = np.clip((1 - r) * n / 3.0, 0, 1)
    z = np.sqrt(np.clip(1 - r ** 2, 0, 1))
    L = np.array([-0.45, -0.55, 0.70])
    L = L / np.linalg.norm(L)
    nx, ny, nz = xx / rx, yy / ry, z
    lam = np.clip(nx * L[0] + ny * L[1] + nz * L[2], 0, 1)
    body = np.array(body, np.float32)
    deep = np.array(deep, np.float32)
    rim = np.clip(r, 0, 1) ** 2.2
    col = body[None, None, :] * (1 - rim[..., None]) + deep[None, None, :] * rim[..., None]
    col *= (0.62 + 0.48 * lam)[..., None]
    # light refracted through the glass gathers at the lower right
    caus = np.exp(-(((xx - 0.38) / 0.36) ** 2 + ((yy - 0.42) / 0.30) ** 2))
    col += (body * 0.55 + 60)[None, None, :] * caus[..., None] * 0.55
    # the wire hole, a faint darker band left-right through the middle (seen through the glass)
    hole = np.exp(-((yy / 0.10) ** 2)) * (np.abs(xx) < 0.92)
    col *= (1 - 0.10 * hole)[..., None]
    # the window highlight: a sharp soft-edged blob upper left, and a tiny secondary
    hl = np.exp(-(((xx + 0.36) / 0.20) ** 2 + ((yy + 0.42) / 0.13) ** 2) ** 1.6)
    hl2 = np.exp(-(((xx - 0.30) / 0.08) ** 2 + ((yy + 0.55) / 0.05) ** 2))
    col = col * (1 - 0.9 * hl[..., None]) + 255 * 0.9 * hl[..., None]
    col += 120 * hl2[..., None]
    a = inside * 255
    arr = np.dstack([np.clip(col, 0, 255), a]).astype(np.uint8)
    return _save(arr, f"bead_{name}.png", "RGBA")


def bead_gold():
    return bead("gold", (238, 170, 48), (150, 86, 14))


def bead_red():
    return bead("red", (214, 40, 36), (110, 10, 14))


def shadow(n=128):
    yy, xx = (np.mgrid[0:n, 0:n].astype(np.float32) + 0.5) / n - 0.5
    r = np.hypot(xx, yy) / 0.5
    a = np.clip(1 - r, 0, 1) ** 1.6 * 235
    arr = np.dstack([np.zeros((n, n, 3), np.float32), a]).astype(np.uint8)
    return _save(arr, "shadow.png", "RGBA")


def rshadow(w=256, h=128):
    yy, xx = (np.mgrid[0:h, 0:w].astype(np.float32) + 0.5)
    dx = np.maximum(np.abs(xx - w / 2) - (w / 2 - 0.22 * h), 0)
    dy = np.maximum(np.abs(yy - h / 2) - (h / 2 - 0.22 * h), 0)
    d = np.hypot(dx, dy) / (0.22 * h)
    a = np.clip(1 - d, 0, 1) ** 1.8 * 220
    arr = np.dstack([np.zeros((h, w, 3), np.float32), a]).astype(np.uint8)
    return _save(arr, "rshadow.png", "RGBA")


MAKERS = dict(rug=rug, card=card, birch=birch, frost=frost, bead_gold=bead_gold, bead_red=bead_red, shadow=shadow,
              rshadow=rshadow)


def make(force=False, names=None):
    for k, fn in MAKERS.items():
        if names and k not in names:
            continue
        if force or not (PREP / f"{k}.png").exists():
            fn()


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    make(force="--force" in sys.argv, names=args or None)
    print("made:", len(list(PREP.glob("*.png"))), "files")
