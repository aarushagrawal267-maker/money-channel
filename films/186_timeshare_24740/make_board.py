"""The surfaces of this film: THE BEACH AT GOLDEN HOUR (seen from straight above). scene.py draws the story (the
writing in the sand, the towels, the cards, the envelopes, the sea, the light); this file makes the textures, all
tiled with drawImageRect (never an image shader). No resort, brand or company marks anywhere.

World geometry (world px; x right, y down; 1 world px ~ 1 mm of beach): one stretch of sand, the sea at the bottom.
  A  the hook and the towels     left column,  x -4400 .. -1000, y -3400 .. +2700          (lines 1, 2, 5, 6, 13)
  B  the trade body, the fees    left column,  x -4400 .. -1000, y +5600 .. +11400         (lines 3, 4)
  F  the checklist               left column,  x -4400 .. -1000, y +13800 .. +18400        (line 12)
  D  a week + a bill             right column, x +1000 .. +4400, y -3400 .. +1800          (lines 7, 8)
  E  getting out (the FTC)       right column, x +1000 .. +4400, y +5000 .. +11800         (lines 9, 10, 11)
  the wet sand from y = WET_Y, the sea (foam line) from about y = SEA_Y.

Writes (once; --force redoes it) into assets/prep/:
  sand.png    dry golden sand: tone, grain and wind ripples (ripple pitch 160 world px), seamless; SAND_TEX texels =
              SAND_TILE world px (RGB).
  wet.png     wet sand near the sea: darker, smoother, a faint sheen (RGB, seamless).
  terry.png   terry-cloth loops for the towels (luminance, seamless, 512 px).
  paper.png   off-white card fibre (luminance, seamless, 512 px) for the quote cards, envelopes and the agreement.
  foam.png    sea foam: bubbles and lace (luminance, seamless, 512 px).
  shadow.png  a soft round contact shadow (RGBA, 128 px).
  rshadow.png a soft rounded-rect shadow (RGBA, 256 x 128).

    python3 films/186_timeshare_24740/make_board.py [--force] [name ...]
"""
import pathlib
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

XL, XR = -2700.0, 2700.0                              # the two columns' centres
WET_Y = 18600.0                                       # wet sand begins
SEA_Y = 19700.0                                       # the mean foam line
WORLD = (-9000.0, -9000.0, 9000.0, 26000.0)           # the sand drawn behind everything
SAND_TILE = 2400.0                                    # world px per sand tile
SAND_TEX = 1536                                       # texels per tile
RIPPLES = 15                                          # ripple crests per tile (pitch 160 world px)


def pnoise(h, w, sy, sx, seed):
    """Periodic (tileable) noise, unit std: sy / sx = cut-off in cycles across the tile."""
    rng = np.random.default_rng(seed)
    n = rng.standard_normal((h, w))
    fy = np.fft.fftfreq(h)[:, None] * h / sy
    fx = np.fft.fftfreq(w)[None, :] * w / sx
    out = np.real(np.fft.ifft2(np.fft.fft2(n) * np.exp(-(fx ** 2 + fy ** 2))))
    return ((out - out.mean()) / (out.std() + 1e-9)).astype(np.float32)


def wrap_blur(img, r):
    """Gaussian blur that wraps round the tile's edges (so the tile stays seamless)."""
    pad = max(4, int(r * 6))
    a = np.asarray(img)
    big = np.pad(a, ((pad, pad), (pad, pad)) + ((0, 0),) * (a.ndim - 2), mode="wrap")
    out = np.asarray(Image.fromarray(big).filter(ImageFilter.GaussianBlur(r)))
    return out[pad:-pad, pad:-pad]


def _save(img, name, mode):
    PREP.mkdir(parents=True, exist_ok=True)
    out = PREP / name
    tmp = out.with_suffix(".tmp.png")
    Image.fromarray(img, mode).save(tmp)
    tmp.replace(out)                                  # atomic: render workers may call make() at once
    return out


def _ripple(n, seed, strength=1.0):
    """Wind ripples: asymmetric crests running left-right, warped; returns a shade field (about -1..1)."""
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32) / n            # 0..1 across the tile
    warp = 0.9 * pnoise(n, n, 3.0, 3.0, seed) + 0.25 * pnoise(n, n, 9.0, 9.0, seed + 1)
    ph = RIPPLES * yy + warp * 0.38
    f = ph - np.floor(ph)                                          # 0..1 along one ripple
    # windward face (long, lit) then a short steep lee face (in shadow)
    shade = np.where(f < 0.8, (f / 0.8) * 1.2 - 0.5, 0.7 - (f - 0.8) / 0.2 * 1.6)
    shade = np.convolve(shade.ravel(), np.ones(1), 'same').reshape(shade.shape)
    fade = np.clip(0.75 + 0.3 * pnoise(n, n, 4.0, 4.0, seed + 2), 0.3, 1.0)   # ripples come and go
    return shade * fade * strength


def sand():
    n = SAND_TEX
    tone = pnoise(n, n, 5.0, 5.0, 11)
    blot = pnoise(n, n, 22.0, 22.0, 12)
    grit = pnoise(n, n, 300.0, 300.0, 13)
    rip = _ripple(n, 14)
    base = np.array((224, 188, 138), np.float32)
    col = base[None, None, :] * (1 + 0.03 * tone[..., None] + 0.015 * blot[..., None] + 0.03 * grit[..., None])
    col *= (1 + 0.075 * rip[..., None])
    rng = np.random.default_rng(15)
    r = rng.random((n, n))
    col[r > 0.985] *= np.array((0.78, 0.74, 0.70), np.float32)           # dark mineral grains
    col[r < 0.010] = col[r < 0.010] * 0.6 + np.array((255, 248, 232), np.float32) * 0.4   # quartz glints
    shell = r > 0.9993
    col[shell] = np.array((246, 238, 226), np.float32)                  # shell bits
    return _save(wrap_blur(np.clip(col, 0, 255).astype(np.uint8), 0.6), "sand.png", "RGB")


def wet(n=1024):
    tone = pnoise(n, n, 4.0, 4.0, 21)
    grit = pnoise(n, n, 200.0, 200.0, 22)
    streak = pnoise(n, n, 60.0, 3.0, 23)                                 # backwash streaks (run down-up)
    base = np.array((170, 136, 96), np.float32)
    col = base[None, None, :] * (1 + 0.04 * tone[..., None] + 0.02 * grit[..., None] + 0.03 * streak[..., None])
    sheen = np.clip(pnoise(n, n, 6.0, 6.0, 24) - 0.6, 0, 2)[..., None] * 0.12
    col = col * (1 - sheen) + np.array((250, 226, 190), np.float32) * sheen
    rng = np.random.default_rng(25)
    r = rng.random((n, n))
    col[r > 0.995] *= 0.8
    return _save(wrap_blur(np.clip(col, 0, 255).astype(np.uint8), 0.7), "wet.png", "RGB")


def terry(n=512):
    a = pnoise(n, n, 140.0, 140.0, 31)
    b = pnoise(n, n, 40.0, 40.0, 32)
    rng = np.random.default_rng(33)
    loops = rng.random((n, n))
    lum = np.clip(0.90 + 0.035 * a + 0.02 * b + 0.05 * (loops - 0.5), 0, 1)
    yy, xx = np.mgrid[0:n, 0:n]
    lum *= 1 - 0.035 * ((yy // 2 + xx // 2) % 2)                          # the weave, faintly (period 4: seamless)
    img = wrap_blur((lum * 255).astype(np.uint8), 0.6)
    return _save(np.stack([img] * 3, -1), "terry.png", "RGB")


def paper(n=512):
    a = pnoise(n, n, 200.0, 200.0, 41)
    b = pnoise(n, n, 10.0, 10.0, 42)
    fib = pnoise(n, n, 400.0, 30.0, 43)
    lum = np.clip(0.965 + 0.012 * a + 0.015 * b + 0.01 * fib, 0, 1)
    img = (lum * 255).astype(np.uint8)
    return _save(np.stack([img] * 3, -1), "paper.png", "RGB")


def foam(n=512):
    a = pnoise(n, n, 60.0, 60.0, 51)
    b = pnoise(n, n, 18.0, 18.0, 52)
    lace = np.abs(pnoise(n, n, 12.0, 12.0, 53))
    lum = np.clip(0.5 + 0.35 * a + 0.2 * b - 0.6 * (lace < 0.18), 0, 1)
    img = wrap_blur((lum * 255).astype(np.uint8), 0.8)
    return _save(np.stack([img] * 3, -1), "foam.png", "RGB")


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


MAKERS = dict(sand=sand, wet=wet, terry=terry, paper=paper, foam=foam, shadow=shadow, rshadow=rshadow)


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
