"""The board of this film: THE CUTTING TABLE. A deep bottle-green self-healing cutting mat under a warm work lamp,
the kind a dressmaker cuts on: a one-inch grid printed in pale cream (a heavier line every five inches, a faint
dashed half-inch line between), faint 45-degree guide lines, a slightly pebbled vinyl surface, and the pale hairline
scores a rotary cutter and a craft knife leave in it over years of use. It is dark enough that the burned captions
read on it anywhere. Everything on it (the tissue pattern, the shears, the pins, the tape measure, the swatch cards,
the elastic, the care label, the portable television, the tailor's chalk, the photo prints) is drawn by scene.py.

Writes (once; --force redoes it) a seamless 2048 px tile: assets/prep/mat.png. scene.py's MatBoard draws it at
5120 world px a tile, so one inch of the grid is INCH = 256 world px (20 inches a tile, lines on multiples of 256).

    python3 films/109_sara_blakely/make_board.py [--force]
"""
import math
import pathlib
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"
SKILL = HERE.parents[1] / ".claude" / "skills" / "cinematic-film" / "scripts"
TILE_WORLD = 5120                     # world px per tile (scene.py)
INCHES = 20                           # grid inches per tile -> INCH = 256 world px
MAT = np.array([25, 72, 51], np.float32)           # bottle-green vinyl
MAT_DARK = np.array([17, 52, 37], np.float32)
LINE = np.array([214, 226, 182], np.float32)       # the printed grid (pale cream with a green cast)
SCORE = np.array([92, 140, 112], np.float32)       # a healed knife score: paler, a little milky


def _noise(size, scale, seed):
    sys.path.insert(0, str(SKILL))
    from prep_assets import tile_noise
    return tile_noise(size, scale, seed)


def _save(img, name):
    PREP.mkdir(parents=True, exist_ok=True)
    out = PREP / name
    tmp = out.with_suffix(".tmp.png")
    Image.fromarray(img).save(tmp)
    tmp.replace(out)                                 # atomic: render workers may call make() at once
    return out


def _lines_mask(size, ss=4):
    """Grid, half-inch dashes and 45-degree guides, drawn 4x supersampled with wrap-around, as alpha masks."""
    S = size * ss
    step = S / INCHES
    m1 = Image.new("L", (S, S), 0)          # inch lines
    m5 = Image.new("L", (S, S), 0)          # every 5 inches
    mh = Image.new("L", (S, S), 0)          # dashed half-inch lines
    md = Image.new("L", (S, S), 0)          # 45-degree guides
    d1, d5, dh, dd = (ImageDraw.Draw(m) for m in (m1, m5, mh, md))
    w1, w5, wh, wd = int(2.2 * ss), int(4.6 * ss), int(1.4 * ss), int(1.6 * ss)
    for k in range(INCHES + 1):
        p = round(k * step)
        dr, w = (d5, w5) if k % 5 == 0 else (d1, w1)
        for q in (p - S, p, p + S):
            dr.rectangle([q - w // 2, 0, q + w - w // 2 - 1, S], fill=255)
            dr.rectangle([0, q - w // 2, S, q + w - w // 2 - 1], fill=255)
        ph = round((k + 0.5) * step)
        dash = step / 8
        for j in range(INCHES * 8):
            if j % 2:
                continue
            a, b = j * dash, j * dash + dash * 0.9
            dh.rectangle([ph - wh // 2, a, ph + wh - wh // 2 - 1, b], fill=255)
            dh.rectangle([a, ph - wh // 2, b, ph + wh - wh // 2 - 1], fill=255)
    for off in (-S, 0, S):                  # 45-degree guides through the tile corners (period = the tile)
        dd.line([(off, 0), (off + S, S)], fill=255, width=wd)
        dd.line([(off, S), (off + S, 0)], fill=255, width=wd)
    out = []
    for m in (m1, m5, mh, md):
        out.append(np.asarray(m.resize((size, size), Image.LANCZOS), np.float32) / 255.0)
    return out


def _scores(size, rng, n=170, ss=3):
    """Healed knife scores: long straight hairlines (rotary cuts along a ruler) and short craft-knife nicks."""
    S = size * ss
    m = Image.new("L", (S, S), 0)
    d = ImageDraw.Draw(m)
    for i in range(n):
        x, y = rng.uniform(0, S, 2)
        if i < 30:                                       # long rotary cuts, mostly square to the grid
            ang = rng.choice([0, 90, 0, 90, 45, -45]) + rng.normal(0, 0.6)
            ln = rng.uniform(0.15, 0.55) * S
            a = rng.integers(70, 140)
        else:
            ang = rng.uniform(0, 180)
            ln = rng.uniform(0.01, 0.06) * S
            a = rng.integers(60, 160)
        dx, dy = ln * math.cos(math.radians(ang)), ln * math.sin(math.radians(ang))
        for ox in (-S, 0, S):
            for oy in (-S, 0, S):
                d.line([(x + ox, y + oy), (x + dx + ox, y + dy + oy)], fill=int(a), width=max(1, int(0.9 * ss)))
    m = m.resize((size, size), Image.LANCZOS).filter(ImageFilter.GaussianBlur(0.35))
    return np.asarray(m, np.float32) / 255.0


def make_mat(size=2048):
    rng = np.random.default_rng(109)
    # vinyl: a soft mottling, a fine pebble, a little sheen variation
    mott = 0.55 * _noise(size, 7, 1) + 0.35 * _noise(size, 24, 2)
    pebble = 0.6 * _noise(size, 900, 3) + 0.4 * _noise(size, 420, 4)
    base = MAT[None, None, :] * (1 + 0.045 * mott[..., None]) + (MAT_DARK - MAT)[None, None, :] * (
        0.5 + 0.5 * np.tanh(0.8 * _noise(size, 3, 5)))[..., None] * 0.35
    img = base * (1 + 0.035 * pebble[..., None])
    # scores sit IN the vinyl, under the print
    sc = _scores(size, rng)
    img = img * (1 - 0.55 * sc[..., None]) + SCORE[None, None, :] * (0.55 * sc[..., None])
    # the print: slightly worn (rubbed lighter in patches), grid lines first, the 5-inch lines over them
    m1, m5, mh, md = _lines_mask(size)
    wear = np.clip(0.82 + 0.18 * _noise(size, 30, 6) - 0.25 * np.clip(_noise(size, 6, 7) - 1.1, 0, 1), 0.45, 1.0)
    for m, a in ((md, 0.09), (mh, 0.15), (m1, 0.26), (m5, 0.42)):
        k = (m * a * wear)[..., None]
        img = img * (1 - k) + LINE[None, None, :] * k
    # dust and grit
    sp = rng.random((size, size))
    img[sp > 0.99955] = img[sp > 0.99955] * 0.55 + LINE * 0.45
    img[sp < 0.0004] *= 0.6
    return _save(img.clip(0, 255).astype(np.uint8), "mat.png")


def make(force=False):
    p = PREP / "mat.png"
    return [p if (p.exists() and not force) else make_mat()]


if __name__ == "__main__":
    for p in make(force="--force" in sys.argv):
        print(p)
