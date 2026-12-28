"""The textures of this film: THE VIEWPORT AFTER HOURS (a 3D-modelling viewport left open at night: a graphite floor
with an isometric grid, the red X and green Y axis lines, clay and lacquered voxel blocks, orange selection outlines,
dashed wireframes, a reference-image plane). scene.py draws the grid, the blocks, the gizmos and every word; this file
makes the surfaces (tiled with drawImageRect, never an image shader) and the soft shadows.

Writes (once; --force redoes it) into assets/prep/:
  floor.png     graphite viewport floor (RGB, seamless, 1024 px = FLOOR_W world px): fine noise, a faint mottling,
                like a matte render of a grey ground plane.
  shadow.png    a soft round contact shadow (RGBA, 128 px).
  rshadow.png   a soft rounded-rect shadow (RGBA, 256 x 128).
  blob.png      a soft iso-rhombus contact shadow (RGBA, 256 x 128): the shadow a block column casts on the floor.

    python3 films/170_meta_reality_labs_83b/make_board.py [--force] [name ...]
"""
import pathlib
import sys

import numpy as np
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

FLOOR_W = 2400.0                    # world px covered by one floor.png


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


def floor(n=1024):
    fine = pnoise(n, n, 380.0, 380.0, 11)
    mid = pnoise(n, n, 40.0, 40.0, 12)
    cloud = pnoise(n, n, 5.0, 5.0, 13)
    base = np.array([40, 42, 46], np.float32)
    k = 1.0 + 0.035 * fine + 0.025 * mid + 0.04 * cloud
    img = base * k[..., None]
    img[..., 2] += 1.5 * cloud                         # a cool cast in the mottling
    return _save(np.clip(img, 0, 255).astype(np.uint8), "floor.png", "RGB")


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


def blob(w=256, h=128):
    """A soft rhombus (an iso footprint) that fades out from its middle: drawn under block columns."""
    yy, xx = (np.mgrid[0:h, 0:w].astype(np.float32) + 0.5)
    d = np.abs(xx - w / 2) / (w / 2) + np.abs(yy - h / 2) / (h / 2)      # 1 = the rhombus edge
    a = np.clip((1.0 - d) / 0.45, 0, 1) ** 1.3 * 230
    arr = np.dstack([np.zeros((h, w, 3), np.float32), a]).astype(np.uint8)
    return _save(arr, "blob.png", "RGBA")


MAKERS = dict(floor=floor, shadow=shadow, rshadow=rshadow, blob=blob)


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
