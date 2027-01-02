"""The surfaces of this film: THE LOCKER ROOM AFTER THE SHIFT (a wall of steel box lockers, seen straight on).
scene.py draws the story (the sign-painted words, the recoloured doors, the notices, magnets, tags and padlocks, the
lamp light); this file makes the textures, all tiled with drawImageRect (never an image shader). No brand, company
or employer mark anywhere.

World geometry (world px; x right, y down): one wall of box lockers on a grid of P = 560 world px (door seams on
x = k * P, y = m * P). Each cluster is six doors wide (3360 px):
  left column  x -4480 .. -1120 (centre XL = -2800):  A the hook (top), B the example (middle), C what plans promise
  right column x +1120 .. +4480 (centre XR = +2800):  F the lesson (top), E vesting (middle), D one in five (bottom)
  E's vesting bank is a 10 x 10 block of small lockers (pitch PS = 336) set into the wall in place of 6 x 6 doors.

Writes (once; --force redoes it) into assets/prep/:
  wall.png    6 x 6 petrol-blue enamel doors (louvres, brass card frames, latches and hasps, bevels, scuffs, chips),
              seamless; WALL_TEX texels = WALL_TILE (= 6 P) world px (RGB).
  lum.png     the same doors as relief only (grey, flat enamel ~ 0.92): multiplied over a recoloured door.
  plum.png    the same relief, softened (seams and louvres show through sign paint).
  small.png   10 x 10 small lockers (pitch PS), colour; slum.png its relief.
  paper.png   off-white paper fibre (grey, seamless, 512 px) for the notices and tags.
  shadow.png  a soft round contact shadow (RGBA, 128 px); rshadow.png a soft rounded-rect shadow (RGBA, 256 x 128).

    python3 films/187_401k_match_50_percent/make_board.py [--force] [name ...]
"""
import pathlib
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

P = 560.0                                  # door pitch (world px)
PS = 336.0                                 # small-locker pitch (E's bank)
XL, XR = -2800.0, 2800.0                   # column centres
WALL_TILE = 6 * P                          # world px per wall tile
WALL_TEX = 2304                            # texels per wall tile (384 per door)
SMALL_TILE = 10 * PS                       # = 3360 world px
SMALL_TEX = 2300                           # texels per small tile (230 per door)
ENAMEL = np.array((36, 86, 100), np.float32)   # petrol-blue enamel (before the lamp light)
SS = 2                                     # supersampling for the drawn doors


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
    tmp.replace(out)                          # atomic: render workers may call make() at once
    return out


def _relief(n_doors, tex, seed, small=False):
    """Relief (height/shade) field of a grid of doors, 0..1-ish, plus masks: returns (shade, masks) at tex x tex.
    shade 1.0 = flat lit enamel; seams ~0.12; louvre slots ~0.25; bevels 1.08 / 0.86."""
    N = tex * SS
    d = N / n_doors                          # texels per door (supersampled)
    k = d / (PS if small else P)             # texels per world px
    sh = Image.new("F", (N, N), 1.0)
    dr = ImageDraw.Draw(sh)
    brass = Image.new("L", (N, N), 0)
    db = ImageDraw.Draw(brass)
    card = Image.new("L", (N, N), 0)
    dc = ImageDraw.Draw(card)
    steel = Image.new("L", (N, N), 0)
    ds = ImageDraw.Draw(steel)
    rng = np.random.default_rng(seed)
    gap = 9 * k
    for j in range(n_doors):
        for i in range(n_doors):
            x0, y0 = i * d, j * d
            fx0, fy0, fx1, fy1 = x0 + gap, y0 + gap, x0 + d - gap, y0 + d - gap
            dr.rectangle([x0, y0, x0 + d, y0 + d], fill=0.12)                     # the frame / seam
            dr.rectangle([fx0, fy0, fx1, fy1], fill=1.0)
            b = 7 * k                                                             # pressed bevel
            dr.rectangle([fx0, fy0, fx1, fy0 + b], fill=1.09)
            dr.rectangle([fx0, fy0, fx0 + b, fy1], fill=1.05)
            dr.rectangle([fx0, fy1 - b, fx1, fy1], fill=0.84)
            dr.rectangle([fx1 - b, fy0, fx1, fy1], fill=0.88)
            cxd = (fx0 + fx1) / 2
            # louvres (top; small lockers: 3 slots)
            nl, lw, lh, lp, ly = (3, 150, 14, 30, 34) if small else (4, 290, 15, 34, 46)
            for s in range(nl):
                yy = fy0 + ly * k + s * lp * k
                dr.rectangle([cxd - lw / 2 * k, yy - 4 * k, cxd + lw / 2 * k, yy], fill=1.1)      # lit lip
                dr.rectangle([cxd - lw / 2 * k, yy, cxd + lw / 2 * k, yy + lh * k], fill=0.52)
                dr.rectangle([cxd - lw / 2 * k, yy + lh * k, cxd + lw / 2 * k, yy + (lh + 5) * k], fill=0.88)
            if not small:                                                         # a second louvre set, bottom
                for s in range(2):
                    yy = fy1 - 50 * k - (s + 1) * 34 * k
                    dr.rectangle([cxd - 145 * k, yy - 4 * k, cxd + 145 * k, yy], fill=1.08)
                    dr.rectangle([cxd - 145 * k, yy, cxd + 145 * k, yy + 15 * k], fill=0.56)
                    dr.rectangle([cxd - 145 * k, yy + 15 * k, cxd + 145 * k, yy + 20 * k], fill=0.9)
            # brass card frame (blank card) under the louvres
            cw, chh, cy = (84, 46, 136) if small else (128, 66, 232)
            c0x, c0y = cxd - cw / 2 * k, fy0 + cy * k
            db.rectangle([c0x, c0y, c0x + cw * k, c0y + chh * k], fill=255)
            dc.rectangle([c0x + 7 * k, c0y + 7 * k, c0x + (cw - 7) * k, c0y + (chh - 7) * k], fill=255)
            dr.rectangle([c0x - 3 * k, c0y + chh * k, c0x + (cw + 3) * k, c0y + (chh + 5) * k], fill=0.7)
            # latch: a recessed handle on the right, a hasp below it
            hx = fx1 - (52 if small else 74) * k
            hy = (fy0 + fy1) / 2 + (30 if small else 20) * k
            hw, hh = (22, 80) if small else (34, 150)
            dr.rounded_rectangle([hx - hw / 2 * k, hy - hh / 2 * k, hx + hw / 2 * k, hy + hh / 2 * k],
                                 radius=8 * k, fill=0.45)
            dr.rounded_rectangle([hx - hw / 2 * k + 3 * k, hy - hh / 2 * k + 3 * k, hx + hw / 2 * k - 3 * k,
                                  hy - hh / 2 * k + 12 * k], radius=4 * k, fill=0.3)
            ds.rounded_rectangle([hx - (hw / 2 - 6) * k, hy - (hh / 2 - 14) * k, hx + (hw / 2 - 6) * k,
                                  hy + (hh / 2 - 6) * k], radius=5 * k, fill=255)      # the steel lift handle
            hz = hy + (hh / 2 + 30) * k
            ds.rounded_rectangle([hx - 14 * k, hz - 16 * k, hx + 14 * k, hz + 16 * k], radius=5 * k, fill=255)
            dr.ellipse([hx - 6 * k, hz - 6 * k, hx + 6 * k, hz + 6 * k], fill=0.2)        # the hasp's eye
            if small:                                                               # a key cylinder
                dr.ellipse([hx - 12 * k, hz + 40 * k, hx + 12 * k, hz + 64 * k], fill=0.5)
            # wear: scratches, chips at edges and round the latch
            for _ in range(int(rng.integers(3, 9))):
                sx, sy = rng.uniform(fx0, fx1), rng.uniform(fy0, fy1)
                ang = rng.uniform(-0.5, 0.5) + (np.pi / 2 if rng.random() < 0.3 else 0)
                ln = rng.uniform(20, 90) * k
                dr.line([sx, sy, sx + np.cos(ang) * ln, sy + np.sin(ang) * ln], fill=float(rng.uniform(1.08, 1.16)),
                        width=max(1, int(1.6 * k)))
            for _ in range(int(rng.integers(0, 4))):
                edge = rng.integers(4)
                t = rng.uniform(0.05, 0.95)
                if edge == 0:
                    sx, sy = fx0 + t * (fx1 - fx0), fy0 + 4 * k
                elif edge == 1:
                    sx, sy = fx0 + t * (fx1 - fx0), fy1 - 4 * k
                elif edge == 2:
                    sx, sy = fx0 + 4 * k, fy0 + t * (fy1 - fy0)
                else:
                    sx, sy = hx + rng.uniform(-40, 40) * k, hy + rng.uniform(-90, 90) * k
                r = rng.uniform(2, 5) * k
                ds.ellipse([sx - r, sy - r * 0.7, sx + r, sy + r * 0.7], fill=int(rng.uniform(70, 150)))
    sh = np.asarray(sh, np.float32)
    masks = [np.asarray(m, np.float32) / 255 for m in (brass, card, steel)]
    # downsample (anti-aliased)
    def down(a):
        return a.reshape(tex, SS, tex, SS).mean(axis=(1, 3))
    return down(sh), [down(m) for m in masks], rng


def _doors(n_doors, tex, seed, small=False):
    shade, (brass, card, steel), rng = _relief(n_doors, tex, seed, small)
    n = tex
    d = n / n_doors
    grime = pnoise(n, n, 8.0, 8.0, seed + 1)
    fine = pnoise(n, n, 160.0, 160.0, seed + 2)
    streak = pnoise(n, n, 90.0, 6.0, seed + 3)                       # vertical wipe streaks in the enamel
    # per-door tint
    tint = np.ones((n, n), np.float32)
    for j in range(n_doors):
        for i in range(n_doors):
            tint[int(j * d):int((j + 1) * d), int(i * d):int((i + 1) * d)] = 1 + rng.uniform(-0.045, 0.045)
    yy = (np.arange(n, dtype=np.float32) % d) / d                    # 0..1 down each door
    vgrad = (1.04 - 0.08 * yy)[:, None]                              # lighter at the top of each door
    lum = shade * tint * vgrad * (1 + 0.025 * grime + 0.018 * fine + 0.012 * streak)
    col = ENAMEL[None, None, :] * lum[..., None]
    # grime near the latch side, lower half (hands): darker
    col *= (1 - 0.04 * np.clip(grime, 0, 2))[..., None]
    steel_rgb = np.array((104, 112, 118), np.float32) * (0.9 + 0.2 * np.clip(shade, 0.4, 1.2))[..., None]
    brass_rgb = np.array((140, 110, 60), np.float32) * (0.9 + 0.15 * fine)[..., None]
    card_rgb = np.array((150, 142, 122), np.float32) * (0.985 + 0.008 * fine)[..., None]
    col = col * (1 - steel[..., None]) + steel_rgb * steel[..., None]
    col = col * (1 - brass[..., None]) + brass_rgb * brass[..., None]
    col = col * (1 - card[..., None]) + card_rgb * card[..., None]
    colour = np.clip(col, 0, 255).astype(np.uint8)
    rel = np.clip((0.35 + 0.65 * shade) * 0.92 * (1 + 0.02 * grime + 0.015 * fine), 0, 1.15)
    rel = rel * (1 - 0.25 * steel) * (1 - 0.15 * brass)
    relief = np.clip(rel / 1.15 * 255 * 1.15, 0, 255).astype(np.uint8)
    soft = np.clip(0.8 + 0.2 * np.clip(shade, 0, 1.1) / 1.0, 0, 1.08)   # paint over the relief: gentler
    soft = np.clip(soft / 1.08 * 255 * (1 + 0.02 * grime), 0, 255).astype(np.uint8)
    return colour, relief, soft


def wall():
    colour, relief, soft = _doors(6, WALL_TEX, 11)
    _save(colour, "wall.png", "RGB")
    _save(np.stack([relief] * 3, -1), "lum.png", "RGB")
    return _save(np.stack([soft] * 3, -1), "plum.png", "RGB")


def small():
    colour, relief, _ = _doors(10, SMALL_TEX, 21, small=True)
    _save(colour, "small.png", "RGB")
    return _save(np.stack([relief] * 3, -1), "slum.png", "RGB")


def paper(n=512):
    a = pnoise(n, n, 200.0, 200.0, 41)
    b = pnoise(n, n, 10.0, 10.0, 42)
    fib = pnoise(n, n, 400.0, 30.0, 43)
    lum = np.clip(0.965 + 0.012 * a + 0.015 * b + 0.01 * fib, 0, 1)
    img = (lum * 255).astype(np.uint8)
    return _save(np.stack([img] * 3, -1), "paper.png", "RGB")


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


MAKERS = dict(wall=wall, small=small, paper=paper, shadow=shadow, rshadow=rshadow)
FILES = dict(wall="plum.png", small="slum.png")


def make(force=False, names=None):
    for name, fn in MAKERS.items():
        if names and name not in names:
            continue
        if force or not (PREP / FILES.get(name, f"{name}.png")).exists():
            fn()


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    make("--force" in sys.argv, args or None)
    print("textures in", PREP)
