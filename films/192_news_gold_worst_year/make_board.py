"""The surfaces of this film: THE ASSAY BENCH AT DAWN (a refinery assay lab's black soapstone bench, from straight
above, in the first light through a steel-framed window, with the muffle furnace glowing at its head). scene.py draws
the story (the bar, the rule, the crucibles, the slips, the inlaid type, the light); this file makes the textures, all
tiled with drawImageRect (never an image shader). No maker's, refiner's, brand or agency marks anywhere.

World geometry (world px; x right, y down; 1 world px ~ 0.25 mm): the bench runs down the frame.
  left column  XL = -2350: A hook (y 0), B the bar to scale (6000), C safe haven photo (12000), D rates (18000)
  right column XR = +2350: I minutes (0), H both ways (6000), G cheaper (12000), F dollar (18000), E 0% vs 5% (24000)
  the furnace mouth sits above A (y < -1400); the window is off the left edge of the bench.

Writes (once; --force redoes it) into assets/prep/:
  soapstone.png  black soapstone: dark grey-green, faint pale veins, fine scratches, a worn sheen (RGB, seamless)
  lime.png       the inlay's fill: a luminance mask with pits and a little grain (RGB, seamless, 512 px)
  steel.png      brushed steel, streaks along x (RGB, seamless, 512 x 256)
  paper.png      off-white paper fibre (luminance, seamless, 512 px) for slips, the minutes, photo borders
  clay.png       fire clay: mottled, speckled (RGB, seamless, 512 px) for the crucibles
  bone.png       bone ash: chalky, fine pores (luminance, seamless, 256 px) for the cupels
  shadow.png     a soft round contact shadow (RGBA, 128 px)
  rshadow.png    a soft rounded-rect shadow (RGBA, 256 x 128)

    python3 films/192_news_gold_worst_year/make_board.py [--force] [name ...]
"""
import pathlib
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

SOAP_TILE = 3600.0                                  # world px per soapstone tile
SOAP_TEX = 1536                                     # texels per tile
LIME_W = 900.0                                      # world px per lime-mask tile
STEEL_W = 1400.0
PAPER_W = 1600.0
CLAY_W = 900.0
BONE_W = 500.0
SLAB_H = 7200.0                                     # the bench's slab seams (every SLAB_H world px down)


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
    tmp.replace(out)                                 # atomic: render workers may call make() at once
    return out


def soapstone():
    n = SOAP_TEX
    a = pnoise(n, n, 6.0, 6.0, 11)                   # broad clouds
    b = pnoise(n, n, 40.0, 40.0, 12)                 # mottle
    c = pnoise(n, n, 300.0, 300.0, 13)               # fine grain
    base = np.array((40, 44, 43), np.float32)
    col = base[None, None, :] * (1 + 0.10 * a[..., None] + 0.05 * b[..., None] + 0.035 * c[..., None])
    # pale talc veins: thin ridges of a warped noise field
    v1 = pnoise(n, n, 2.2, 1.4, 14) + 0.12 * pnoise(n, n, 14.0, 14.0, 15)
    vein = np.exp(-(v1 / 0.035) ** 2) * np.clip(pnoise(n, n, 2.0, 2.0, 16) * 0.6 + 0.2, 0, 1)
    v2 = pnoise(n, n, 1.6, 2.6, 17) + 0.1 * pnoise(n, n, 16.0, 16.0, 18)
    vein2 = np.exp(-(v2 / 0.02) ** 2) * 0.45 * np.clip(pnoise(n, n, 2.0, 2.0, 20) * 0.6 + 0.1, 0, 1)
    haze = np.exp(-(v1 / 0.2) ** 2) * 0.18
    vv = np.clip(vein + vein2 + haze, 0, 1.2)[..., None]
    col = col * (1 - 0.35 * vv) + np.array((112, 120, 116), np.float32) * 0.35 * vv
    # fine scratches: short straight light strokes at a few angles
    img = Image.fromarray(np.clip(col, 0, 255).astype(np.uint8), "RGB")
    sc = Image.new("L", (n, n), 0)
    d = ImageDraw.Draw(sc)
    rng = np.random.default_rng(19)
    for _ in range(520):
        x, y = rng.uniform(0, n, 2)
        ang = rng.choice([0.2, 0.25, -0.6, 1.3]) + rng.normal(0, 0.08)
        L = rng.uniform(20, 140)
        x1, y1 = x + L * np.cos(ang), y + L * np.sin(ang)
        val = int(rng.uniform(18, 60))
        for ox in (-n, 0, n):
            for oy in (-n, 0, n):
                d.line([(x + ox, y + oy), (x1 + ox, y1 + oy)], fill=val, width=1)
    sc = np.asarray(sc.filter(ImageFilter.GaussianBlur(0.6)), np.float32)[..., None] / 255.0
    col = np.asarray(img, np.float32) + sc * 70
    pits = rng.random((n, n))
    col[pits > 0.9975] *= 0.6
    im = Image.fromarray(np.clip(col, 0, 255).astype(np.uint8), "RGB").filter(ImageFilter.GaussianBlur(0.45))
    return _save(np.asarray(im), "soapstone.png", "RGB")


def lime(n=512):
    a = pnoise(n, n, 120.0, 120.0, 21)
    b = pnoise(n, n, 14.0, 14.0, 22)
    lum = np.clip(0.93 + 0.035 * a + 0.03 * b, 0, 1)
    rng = np.random.default_rng(23)
    pit = rng.random((n, n))
    lum[pit > 0.992] *= 0.55
    lum[pit > 0.9985] *= 0.5
    img = (lum * 255).astype(np.uint8)
    im = Image.fromarray(np.stack([img] * 3, -1), "RGB").filter(ImageFilter.GaussianBlur(0.5))
    return _save(np.asarray(im), "lime.png", "RGB")


def steel(w=512, h=256):
    a = pnoise(h, w, 160.0, 2.0, 31)                 # streaks along x
    b = pnoise(h, w, 60.0, 60.0, 32)
    lum = np.clip(0.80 + 0.06 * a + 0.03 * b, 0, 1)
    col = np.stack([lum * 196, lum * 202, lum * 206], -1)
    return _save(np.clip(col, 0, 255).astype(np.uint8), "steel.png", "RGB")


def paper(n=512):
    a = pnoise(n, n, 200.0, 200.0, 41)
    b = pnoise(n, n, 10.0, 10.0, 42)
    fib = pnoise(n, n, 400.0, 30.0, 43)
    lum = np.clip(0.955 + 0.015 * a + 0.02 * b + 0.012 * fib, 0, 1)
    img = (lum * 255).astype(np.uint8)
    return _save(np.stack([img] * 3, -1), "paper.png", "RGB")


def clay(n=512):
    a = pnoise(n, n, 50.0, 50.0, 51)
    b = pnoise(n, n, 8.0, 8.0, 52)
    base = np.array((196, 122, 84), np.float32)
    col = base[None, None, :] * (1 + 0.07 * a[..., None] + 0.06 * b[..., None])
    rng = np.random.default_rng(53)
    sp = rng.random((n, n))
    col[sp > 0.985] *= 0.7
    col[sp < 0.01] = col[sp < 0.01] * 0.5 + np.array((240, 220, 200)) * 0.5
    im = Image.fromarray(np.clip(col, 0, 255).astype(np.uint8), "RGB").filter(ImageFilter.GaussianBlur(0.6))
    return _save(np.asarray(im), "clay.png", "RGB")


def bone(n=256):
    a = pnoise(n, n, 60.0, 60.0, 61)
    lum = np.clip(0.92 + 0.03 * a, 0, 1)
    rng = np.random.default_rng(62)
    lum[rng.random((n, n)) > 0.99] *= 0.85
    img = (lum * 255).astype(np.uint8)
    return _save(np.stack([img] * 3, -1), "bone.png", "RGB")


def shadow(n=128):
    y, x = np.mgrid[0:n, 0:n].astype(np.float32)
    r = np.hypot(x - n / 2 + 0.5, y - n / 2 + 0.5) / (n / 2)
    a = np.clip(1 - r, 0, 1) ** 2.2
    img = np.zeros((n, n, 4), np.uint8)
    img[..., 3] = (a * 255).astype(np.uint8)
    return _save(img, "shadow.png", "RGBA")


def rshadow(w=256, h=128):
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).rounded_rectangle([w * 0.12, h * 0.2, w * 0.88, h * 0.8], radius=h * 0.1, fill=255)
    m = m.filter(ImageFilter.GaussianBlur(h * 0.12))
    img = np.zeros((h, w, 4), np.uint8)
    img[..., 3] = np.asarray(m)
    return _save(img, "rshadow.png", "RGBA")


MAKERS = dict(soapstone=soapstone, lime=lime, steel=steel, paper=paper, clay=clay, bone=bone, shadow=shadow,
              rshadow=rshadow)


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
