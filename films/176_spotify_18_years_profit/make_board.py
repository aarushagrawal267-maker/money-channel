"""The textures of this film: THE CONTROL ROOM AFTER THE SESSION (a large recording console at night, seen from
straight above). scene.py draws every module, readout, fader and word; this file makes the surfaces (tiled with
drawImageRect, never an image shader) and soft shadows.

Writes (once; --force redoes it) into assets/prep/:
  alu.png      the console's face: dark slate-blue anodised aluminium, brushed top to bottom, a faint mottling
               (RGB, seamless both ways, 1024 px = ALU_TILE world px).
  desk.png     the generic channel strips that fill the desk between the modules: four strips per tile, each a
               column of EQ knobs with coloured caps, small square buttons, a pan pot, a blank scribble strip and a
               long fader slot with a cap; panel seams and screws (RGB, seamless both ways, 1024 x 2048 px =
               DESK_W x DESK_H world px). Kept dark and calm: the modules and their type lead.
  tape.png     masking tape: a creped cream paper with fine fibres (RGB, seamless along x, 512 x 128 px).
  shadow.png   a soft round contact shadow (RGBA, 128 px).
  rshadow.png  a soft rounded-rect shadow (RGBA, 256 x 128).

    python3 films/176_spotify_18_years_profit/make_board.py [--force] [name ...]
"""
import pathlib
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

ALU_TILE = 1400.0                  # world px covered by one alu.png (1024 px)
DESK_W, DESK_H = 1720.0, 3440.0    # world px covered by one desk.png (1024 x 2048 px): 4 strips of 430
TAPE_TILE = 900.0                  # world px covered by one tape.png along the tape (512 px)

ALU = (42, 46, 54)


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


def alu_arr(h, w, seed=0):
    streak = pnoise(h, w, 2.0, 260.0, 41 + seed)       # fine vertical brushing
    streak2 = pnoise(h, w, 6.0, 90.0, 42 + seed)
    mott = pnoise(h, w, 6.0, 6.0, 43 + seed)
    cloud = pnoise(h, w, 2.0, 2.0, 44 + seed)
    k = 1 + 0.028 * streak + 0.02 * streak2 + 0.025 * mott + 0.03 * cloud
    return np.array(ALU, np.float32) * k[..., None]


def alu(n=1024):
    return _save(np.clip(alu_arr(n, n), 0, 255).astype(np.uint8), "alu.png", "RGB")


def desk(w=1024, h=2048):
    """Four generic channel strips (drawn at 2x, then downsampled)."""
    S = 2
    W, H = w * S, h * S
    base = np.clip(alu_arr(H, W, seed=7) * 0.92, 0, 255).astype(np.uint8)
    img = Image.fromarray(base, "RGB")
    d = ImageDraw.Draw(img, "RGBA")
    sw = W // 4                                        # one strip
    rng = np.random.default_rng(5)
    caps = [(150, 150, 146), (58, 92, 150), (64, 132, 84), (168, 52, 46), (190, 150, 60), (150, 150, 146)]
    for s in range(4):
        x0 = s * sw
        cx = x0 + sw // 2
        # panel seam + screws
        d.rectangle([x0, 0, x0 + 3 * S, H], fill=(16, 18, 22, 255))
        d.rectangle([x0 + 3 * S, 0, x0 + 4 * S, H], fill=(70, 76, 86, 160))
        for sy in (60 * S, H - 60 * S):
            for sx in (x0 + 26 * S, x0 + sw - 26 * S):
                d.ellipse([sx - 9 * S, sy - 9 * S, sx + 9 * S, sy + 9 * S], fill=(96, 100, 108, 255))
                d.line([sx - 6 * S, sy, sx + 6 * S, sy], fill=(40, 42, 48, 255), width=3 * S)
        # EQ knobs: two staggered columns
        y = 150 * S
        for i in range(9):
            kx = cx + (-46 if i % 2 == 0 else 46) * S
            r = 40 * S
            d.ellipse([kx - r - 6 * S, y - r + 4 * S, kx + r + 10 * S, y + r + 16 * S], fill=(6, 8, 10, 170))   # shadow
            d.ellipse([kx - r, y - r, kx + r, y + r], fill=(34, 36, 40, 255))
            d.ellipse([kx - r * 0.78, y - r * 0.78, kx + r * 0.78, y + r * 0.78], fill=(54, 56, 62, 255))
            cc = caps[(i // 2 + s) % len(caps)]
            d.ellipse([kx - r * 0.5, y - r * 0.5, kx + r * 0.5, y + r * 0.5], fill=cc + (255,))
            a = rng.uniform(-2.2, 2.2) - np.pi / 2
            d.line([kx + np.cos(a) * r * 0.2, y + np.sin(a) * r * 0.2, kx + np.cos(a) * r * 0.74,
                    y + np.sin(a) * r * 0.74], fill=(232, 232, 228, 255), width=5 * S)
            for tk in range(11):                       # scale dots around the knob
                ta = -np.pi / 2 - 2.4 + 4.8 * tk / 10
                d.ellipse([kx + np.cos(ta) * r * 1.2 - 2 * S, y + np.sin(ta) * r * 1.2 - 2 * S,
                           kx + np.cos(ta) * r * 1.2 + 2 * S, y + np.sin(ta) * r * 1.2 + 2 * S],
                          fill=(150, 154, 160, 200))
            y += 74 * S
        # buttons
        y += 30 * S
        for i in range(3):
            bx = cx + (i - 1) * 62 * S
            lit = rng.random() < 0.25
            fill = (210, 120, 40, 255) if lit else (70, 72, 78, 255)
            d.rounded_rectangle([bx - 22 * S, y - 16 * S, bx + 22 * S, y + 16 * S], radius=5 * S, fill=fill)
        # pan pot
        y += 110 * S
        r = 46 * S
        d.ellipse([cx - r, y - r, cx + r, y + r], fill=(34, 36, 40, 255))
        d.ellipse([cx - r * 0.55, y - r * 0.55, cx + r * 0.55, y + r * 0.55], fill=(120, 120, 118, 255))
        # blank scribble strip (a faint rectangle)
        y += 110 * S
        d.rectangle([x0 + 30 * S, y, x0 + sw - 30 * S, y + 60 * S], fill=(26, 28, 32, 255))
        # fader slot
        y0, y1 = y + 140 * S, H - 140 * S
        d.rounded_rectangle([cx - 8 * S, y0, cx + 8 * S, y1], radius=8 * S, fill=(8, 9, 11, 255))
        for k in range(15):
            ty = y0 + (y1 - y0) * k / 14
            d.line([cx - 60 * S, ty, cx - 26 * S, ty], fill=(150, 154, 160, 170), width=3 * S)
            d.line([cx + 26 * S, ty, cx + 60 * S, ty], fill=(150, 154, 160, 170), width=3 * S)
        fy = y0 + (y1 - y0) * rng.uniform(0.35, 0.75)
        d.rounded_rectangle([cx - 44 * S, fy - 60 * S + 10 * S, cx + 52 * S, fy + 60 * S + 22 * S], radius=10 * S,
                            fill=(4, 5, 6, 150))
        d.rounded_rectangle([cx - 44 * S, fy - 60 * S, cx + 44 * S, fy + 60 * S], radius=10 * S,
                            fill=(176, 176, 170, 255))
        d.rectangle([cx - 44 * S, fy - 3 * S, cx + 44 * S, fy + 3 * S], fill=(250, 250, 246, 255))
    img = img.filter(ImageFilter.GaussianBlur(0.6 * S)).resize((w, h), Image.LANCZOS)
    arr = np.asarray(img).astype(np.float32)
    arr = arr * 0.78 + np.array(ALU, np.float32) * 0.22 * 0.9         # calmer
    return _save(np.clip(arr, 0, 255).astype(np.uint8), "desk.png", "RGB")


def tape(w=512, h=128):
    crepe = pnoise(h, w, 3.0, 120.0, 51)               # the crepe: fine creases across the tape
    fib = pnoise(h, w, 60.0, 30.0, 52)
    cloud = pnoise(h, w, 2.0, 3.0, 53)
    base = np.array([234, 223, 188], np.float32)
    k = 1 + 0.035 * crepe + 0.015 * fib + 0.03 * cloud
    return _save(np.clip(base * k[..., None], 0, 255).astype(np.uint8), "tape.png", "RGB")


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


MAKERS = dict(alu=alu, desk=desk, tape=tape, shadow=shadow, rshadow=rshadow)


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
