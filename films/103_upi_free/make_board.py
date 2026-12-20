"""The board of this film: THE SHOP COUNTER. The top of the wooden counter of a small Indian shop, seen from straight
above at night: planks painted a deep peacock teal (gloss house paint, laid on with a brush along the grain), rubbed
through to the bare timber along the plank edges and in small chips where coins, bags and elbows have worn it, with a
faint grime that collects in the brush marks. Everything else on it is drawn by scene.py and belongs on such a
counter: a hand-painted tin sign, lettering painted straight onto the wood, a laminated QR card held down with tape,
a card machine with its slip, a phone, two rolls of till paper, bill-book chits, a payment speaker, a printed notice
and a price sticker.

Writes assets/prep/counter.png (once; --force redoes it): a seamless 1024 px tile (2458 world px at the engine's
tile), two planks across (a seam every 1229 world px, running top to bottom).

    python3 films/103_upi_free/make_board.py [--force]
"""
import pathlib
import sys

import numpy as np
from PIL import Image, ImageFilter

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"
SKILL = HERE.parents[1] / ".claude" / "skills" / "cinematic-film" / "scripts"
PAINT = np.array([15, 63, 67], np.float32)         # peacock teal under a dim bulb
WOOD = np.array([80, 60, 42], np.float32)          # the timber where the paint is gone
PLANKS = 2                                         # planks per tile (vertical seams)


def _noise(size, scale, seed):
    sys.path.insert(0, str(SKILL))
    from prep_assets import tile_noise
    return tile_noise(size, scale, seed)


def aniso(size, s_rows, s_cols, seed):
    """Tileable noise stretched along the grain: s_rows cycles per tile top to bottom, s_cols across."""
    rng = np.random.default_rng(seed)
    n = rng.standard_normal((size, size))
    fr = np.fft.fftfreq(size)[:, None] * size / s_rows
    fc = np.fft.fftfreq(size)[None, :] * size / s_cols
    out = np.real(np.fft.ifft2(np.fft.fft2(n) * np.exp(-(fr ** 2 + fc ** 2))))
    return (out - out.mean()) / (out.std() + 1e-9)


def _blur(a, r):
    n0, n1 = a.shape
    big = np.tile(a, (3, 3))
    lo, hi = float(big.min()), float(big.max())
    u8 = ((big - lo) / max(1e-6, hi - lo) * 255).astype(np.uint8)
    b = np.asarray(Image.fromarray(u8).filter(ImageFilter.GaussianBlur(r)), np.float32) / 255 * (hi - lo) + lo
    return b[n0:2 * n0, n1:2 * n1]


def _save(img, name):
    PREP.mkdir(parents=True, exist_ok=True)
    out = PREP / name
    tmp = out.with_suffix(".tmp.png")
    Image.fromarray(img).save(tmp)
    tmp.replace(out)                                 # atomic: render workers may call make() at once
    return out


def make_counter(size=1024):
    rng = np.random.default_rng(103)
    yy, xx = np.mgrid[0:size, 0:size].astype(np.float32)
    pw = size / PLANKS
    # each plank has its own grain (offset seeds), so the seams read as separate boards
    grain = np.zeros((size, size), np.float32)
    for k in range(PLANKS):
        g = 0.65 * aniso(size, 3, 150, 11 + k) + 0.35 * aniso(size, 7, 420, 21 + k)
        sl = slice(int(k * pw), int((k + 1) * pw))
        grain[:, sl] = g[:, sl]
    # brush strokes in the paint, along the grain, and a slow mottle (thicker / thinner coats, the bulb)
    brush = 0.6 * aniso(size, 5, 260, 31) + 0.4 * aniso(size, 12, 520, 32)
    mottle = 0.6 * _noise(size, 3, 41) + 0.4 * _noise(size, 7, 42)
    v = 0.030 * grain + 0.022 * brush + 0.040 * mottle
    img = PAINT[None, None, :] * (1 + v[..., None])
    # wear: the paint rubbed through to the wood near each plank edge, and small chips anywhere
    d = np.minimum(xx % pw, pw - (xx % pw))                    # distance to the nearest seam (texture px)
    edge = np.clip(1 - d / 22.0, 0, 1) ** 1.5
    rub = _noise(size, 18, 51) * 0.55 + aniso(size, 10, 90, 52) * 0.45
    chips = _noise(size, 45, 53)
    wear = np.clip((edge * 1.6 + 0.55 * rub - 1.15) * 2.2, 0, 1)
    wear = np.maximum(wear, np.clip((chips - 2.85) * 2.5, 0, 1) * np.clip(rub + 0.4, 0, 1))
    wear = _blur(wear, 0.8)
    wood = WOOD[None, None, :] * (1 + 0.16 * grain[..., None] + 0.06 * _noise(size, 30, 54)[..., None])
    rim = np.clip(_blur(wear, 2.0) - wear, 0, 1)                # a darker lip where the paint film ends
    img = img * (1 - wear[..., None]) + wood * wear[..., None]
    img *= (1 - 0.35 * rim[..., None])
    # grime collects in the low brush marks; a few fine scratches catch the light
    grime = np.clip(-brush - 0.8, 0, 2) * 0.05
    img *= (1 - grime[..., None])
    scr = np.zeros((size, size), np.float32)
    for _ in range(12):
        cx, cy = rng.uniform(0, size, 2)
        a0 = rng.uniform(0, np.pi)
        L = rng.uniform(40, 160)
        for s in np.linspace(-0.5, 0.5, int(L)):
            x, y = int(cx + s * L * np.cos(a0)) % size, int(cy + s * L * np.sin(a0)) % size
            scr[y, x] = 1.0
    scr = _blur(scr, 0.6)
    img += (11 * scr / max(1e-6, scr.max()))[..., None] * np.array([0.7, 1.0, 1.0])
    # the seams: a dark gap, its left lip lit (the bulb is up and to the left), the right lip in shadow
    for k in range(PLANKS):
        x0 = int(round(k * pw))
        cols = [(x0 - 1) % size, x0 % size, (x0 + 1) % size]
        img[:, cols[0]] *= 0.55
        img[:, cols[1]] *= 0.22
        img[:, cols[2]] *= 0.45
        img[:, (x0 - 2) % size] *= 1.08
        img[:, (x0 + 2) % size] *= 0.85
    return _save(img.clip(0, 255).astype(np.uint8), "counter.png")


def make(force=False):
    p = PREP / "counter.png"
    return [p if (p.exists() and not force) else make_counter()]


if __name__ == "__main__":
    for p in make(force="--force" in sys.argv):
        print(p)
