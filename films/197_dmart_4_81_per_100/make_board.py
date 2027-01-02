"""The surfaces of this film: THE CRATE FLOOR AT NIGHT (a retail distribution centre's picking floor seen from straight
above at night). scene.py draws the story (the crate block, the floor paint, the labels, the clipboard, the light);
this file makes the textures, all tiled with drawImageRect (never an image shader). Nothing here carries a word, a
logo or a brand; the crates are generic ventilated plastic crates.

Writes (once; --force redoes it) into assets/prep/:
  floor.png     power-floated concrete, seamless: grey cement with fine aggregate, trowel swirls, faint scuffs and
                a few oil shadows. FLOOR_TILE world px per tile, RGB.
  crate.png     one ventilated plastic crate from straight above (RGBA, 512 px, grey = shading): a thick rim, a
                bevelled inner wall, a base of vent slots, a handle hole in each short side. Tinted per colour with
                a modulate colour filter.
  wear.png      floor-paint wear (RGBA alpha, seamless, 512 px): 1 = full paint, lower where it is scuffed thin.
  paper.png     white label stock (grey, seamless, 256 px).
  board.png     brown hardboard for the clipboard (grey-brown, seamless, 512 px).
  rshadow.png   a soft rounded-rect contact shadow (RGBA, 256 x 128).
  disc.png      a soft round shadow (RGBA, 128 x 128).

    python3 films/197_dmart_4_81_per_100/make_board.py [--force] [name ...]
"""
import pathlib
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

FLOOR_TILE = 4200.0                        # world px per floor tile
FLOOR_TEX = 2048                           # texels per tile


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


def floor():
    n = FLOOR_TEX
    rng = np.random.default_rng(197)
    base = np.array((118, 120, 122), np.float32)
    img = np.ones((n, n, 3), np.float32) * base
    # large soft clouding of a floated slab (darker and lighter patches), a faint warm/cool drift
    img *= (1 + 0.045 * pnoise(n, n, 4, 4, 1) + 0.02 * pnoise(n, n, 14, 14, 2))[..., None]
    img += np.array((2, 1, -1), np.float32) * pnoise(n, n, 3, 3, 3)[..., None]
    # trowel swirls: overlapping arcs, slightly glossier (lighter) than the slab
    sw = Image.new("L", (n, n), 0)
    d = ImageDraw.Draw(sw)
    for _ in range(140):
        cx, cy = rng.uniform(0, n), rng.uniform(0, n)
        r = rng.uniform(80, 260)
        a0 = rng.uniform(0, 360)
        for ox in (-n, 0, n):
            for oy in (-n, 0, n):
                d.arc([cx - r + ox, cy - r + oy, cx + r + ox, cy + r + oy], a0, a0 + rng.uniform(70, 150),
                      fill=int(rng.uniform(20, 60)), width=int(rng.uniform(10, 26)))
    swa = np.asarray(sw.filter(ImageFilter.GaussianBlur(7)), np.float32) / 255
    img *= (1 + 0.08 * swa)[..., None]
    # fine aggregate and cement grain, a few dark and pale specks
    img *= (1 + 0.035 * pnoise(n, n, 500, 500, 4) + 0.02 * pnoise(n, n, 160, 160, 5))[..., None]
    dk = np.clip(pnoise(n, n, 380, 380, 6) - 2.7, 0, 1)
    img *= (1 - 0.45 * dk)[..., None]
    lt = np.clip(pnoise(n, n, 420, 420, 7) - 2.9, 0, 1)
    img += lt[..., None] * 35
    # scuffs: short dark rubber strokes from pallet trucks, and two soft oil shadows
    sc = Image.new("L", (n, n), 0)
    d = ImageDraw.Draw(sc)
    for _ in range(36):
        x, y = rng.uniform(0, n), rng.uniform(0, n)
        ang = rng.normal(0, 0.35) + (0 if rng.random() < 0.5 else np.pi / 2)
        ln = rng.uniform(60, 240)
        for ox in (-n, 0, n):
            for oy in (-n, 0, n):
                d.line([(x + ox, y + oy), (x + ox + np.cos(ang) * ln, y + oy + np.sin(ang) * ln)],
                       fill=int(rng.uniform(60, 130)), width=int(rng.uniform(3, 8)))
    sca = np.asarray(sc.filter(ImageFilter.GaussianBlur(2.5)), np.float32) / 255
    img *= (1 - 0.22 * sca)[..., None]
    oil = np.clip(pnoise(n, n, 2.2, 2.2, 8) - 1.7, 0, None)
    img *= (1 - 0.10 * np.clip(oil, 0, 1.5))[..., None]
    return _save(np.clip(img, 0, 255).astype(np.uint8), "floor.png", "RGB")


def crate(n=512):
    """A crate seen from above. Grey shading (white = lit plastic, dark = holes and shadow) times alpha. Light from
    the top-left: the inner left and top walls are in shade, the inner right and bottom walls catch the light."""
    ss = 2
    N = n * ss
    img = Image.new("L", (N, N), 0)
    alpha = Image.new("L", (N, N), 0)
    d, da = ImageDraw.Draw(img), ImageDraw.Draw(alpha)
    m = int(0.02 * N)
    rr = int(0.07 * N)
    da.rounded_rectangle([m, m, N - m, N - m], radius=rr, fill=255)
    # rim (the lip you lift it by): bright, with a slightly darker outer edge
    d.rounded_rectangle([m, m, N - m, N - m], radius=rr, fill=214)
    d.rounded_rectangle([m + 8, m + 8, N - m - 8, N - m - 8], radius=rr - 8, fill=250)
    # inner walls as four trapezoids (shade by the side they face), each with a row of lattice slots
    w0 = int(0.095 * N)
    w1 = int(0.165 * N)
    walls = [([(w0, w0), (N - w0, w0), (N - w1, w1), (w1, w1)], 150),            # top inner wall: in shade
             ([(w0, w0), (w1, w1), (w1, N - w1), (w0, N - w0)], 138),            # left inner wall: in shade
             ([(N - w0, w0), (N - w0, N - w0), (N - w1, N - w1), (N - w1, w1)], 206),   # right: lit
             ([(w0, N - w0), (w1, N - w1), (N - w1, N - w1), (N - w0, N - w0)], 198)]   # bottom: lit
    for poly, v in walls:
        d.polygon(poly, fill=v)
    k = 9
    for i in range(k):
        f0, f1 = (i + 0.25) / k, (i + 0.75) / k
        a0 = w1 + (N - 2 * w1) * f0
        a1 = w1 + (N - 2 * w1) * f1
        mid0, mid1 = int(w0 + (w1 - w0) * 0.3), int(w0 + (w1 - w0) * 0.75)
        for box, v in (([a0, mid0, a1, mid1], 70), ([mid0, a0, mid1, a1], 62),
                       ([a0, N - mid1, a1, N - mid0], 96), ([N - mid1, a0, N - mid0, a1], 100)):
            d.rounded_rectangle(box, radius=6, fill=v)
    # the base: lighter plastic with a grid of small vent slots between ribs
    d.rectangle([w1, w1, N - w1, N - w1], fill=224)
    bx0, bx1 = w1 + int(0.025 * N), N - w1 - int(0.025 * N)
    cols = rows = 8
    gx = (bx1 - bx0) / cols
    for i in range(cols):
        for j in range(rows):
            x0 = bx0 + i * gx + gx * 0.24
            y0 = bx0 + j * gx + gx * 0.24
            d.rounded_rectangle([x0, y0, x0 + gx * 0.52, y0 + gx * 0.52], radius=int(gx * 0.1), fill=92)
    # the shade the top-left walls throw onto the base
    sh = Image.new("L", (N, N), 0)
    ds = ImageDraw.Draw(sh)
    ds.polygon([(w1, w1), (N - w1, w1), (N - w1, w1 + int(0.05 * N)), (w1 + int(0.05 * N), w1 + int(0.05 * N)),
                (w1 + int(0.05 * N), N - w1), (w1, N - w1)], fill=255)
    sha = np.asarray(sh.filter(ImageFilter.GaussianBlur(14 * ss)), np.float32) / 255
    # handle holes in the two short sides (left and right rims)
    hw, hh = int(0.045 * N), int(0.26 * N)
    for x in (int(0.03 * N), N - int(0.03 * N) - hw):
        d.rounded_rectangle([x, N // 2 - hh // 2, x + hw, N // 2 + hh // 2], radius=hw // 2, fill=36)
    g = np.asarray(img.filter(ImageFilter.GaussianBlur(1.0 * ss)), np.float32) / 255
    g *= 1 - 0.28 * sha
    yy, xx = np.mgrid[0:N, 0:N].astype(np.float32) / N
    g = g * (1.03 - 0.06 * (xx + yy) / 2)
    g *= 1 + 0.015 * pnoise(N, N, 200, 200, 40)
    a = np.asarray(alpha.filter(ImageFilter.GaussianBlur(0.8 * ss)), np.float32) / 255
    out = np.zeros((N, N, 4), np.float32)
    out[..., 0] = out[..., 1] = out[..., 2] = np.clip(g, 0, 1) * 255
    out[..., 3] = a * 255
    im = Image.fromarray(out.astype(np.uint8), "RGBA").resize((n, n), Image.LANCZOS)
    return _save(np.asarray(im), "crate.png", "RGBA")


def wear(n=512):
    a = 0.97 + 0.03 * pnoise(n, n, 40, 40, 50)
    scuff = np.clip(pnoise(n, n, 90, 90, 51) - 1.6, 0, None)
    a -= 0.22 * np.clip(scuff, 0, 1)
    pits = np.clip(pnoise(n, n, 300, 300, 52) - 2.2, 0, 1)
    a -= 0.45 * pits
    streak = np.clip(pnoise(n, n, 6, 120, 53) - 1.8, 0, None)
    a -= 0.12 * np.clip(streak, 0, 1)
    img = np.zeros((n, n, 4), np.uint8)
    img[..., :3] = 255
    img[..., 3] = (np.clip(a, 0, 1) * 255).astype(np.uint8)
    return _save(img, "wear.png", "RGBA")


def paper(n=256):
    a = 0.965 + 0.015 * pnoise(n, n, 120, 120, 20) + 0.012 * pnoise(n, n, 8, 8, 21)
    return _save(np.stack([(np.clip(a, 0, 1) * 255).astype(np.uint8)] * 3, -1), "paper.png", "RGB")


def board(n=512):
    base = np.array((120, 84, 52), np.float32)
    a = 1 + 0.05 * pnoise(n, n, 300, 300, 30) + 0.04 * pnoise(n, n, 20, 20, 31) + 0.03 * pnoise(n, n, 120, 4, 32)
    img = base[None, None, :] * a[..., None]
    return _save(np.clip(img, 0, 255).astype(np.uint8), "board.png", "RGB")


def rshadow(w=256, h=128):
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).rounded_rectangle([w * 0.12, h * 0.2, w * 0.88, h * 0.8], radius=h * 0.1, fill=255)
    m = m.filter(ImageFilter.GaussianBlur(h * 0.12))
    img = np.zeros((h, w, 4), np.uint8)
    img[..., 3] = np.asarray(m)
    return _save(img, "rshadow.png", "RGBA")


def disc(n=128):
    m = Image.new("L", (n, n), 0)
    ImageDraw.Draw(m).ellipse([n * 0.2, n * 0.2, n * 0.8, n * 0.8], fill=255)
    m = m.filter(ImageFilter.GaussianBlur(n * 0.1))
    img = np.zeros((n, n, 4), np.uint8)
    img[..., 3] = np.asarray(m)
    return _save(img, "disc.png", "RGBA")


MAKERS = dict(floor=floor, crate=crate, wear=wear, paper=paper, board=board, rshadow=rshadow, disc=disc)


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
