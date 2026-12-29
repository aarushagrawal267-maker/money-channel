"""The textures and props of this film: THE OPEN WALLET (a giant cognac leather wallet opened flat, seen from above
under a desk lamp at night). scene.py draws every pocket, stitch, receipt row and word; this file makes the surfaces
(tiled with drawImageRect, never an image shader), the props drawn once as images, and soft shadows.

Writes (once; --force redoes it) into assets/prep/:
  leather.png  cognac saddle leather: pebble grain (periodic Voronoi cells, lit from the upper left), creases between
               the pebbles, pores, a slow mottle (RGB, seamless both ways, 1024 px = LEATHER_TILE world px).
  thermal.png  thermal receipt paper: near-white with faint fibres (RGB, seamless, 512 px = PAPER_TILE).
  kraft.png    kraft envelope paper: tan with dark fibres and a mottle (RGB, seamless, 512 px = PAPER_TILE).
  note.png     a STYLISED one-dollar note (no portrait, no real note design, no real wording but ONE and 1): pale
               green paper, a green frame with fine engine-turned lines, a central rosette with a big 1 (RGBA).
  card.png     a matte-black credit card with no brand: a gold chip, a contactless mark, dotted digits (RGBA).
  ticket.png   a paper game ticket: BOSTON CELTICS typed (no logo), ADMIT ONE, section / row / seat left blank,
               a perforated stub (RGBA).
  shadow.png   a soft round contact shadow (RGBA, 128 px).
  rshadow.png  a soft rounded-rect shadow (RGBA, 256 x 128).

    python3 films/178_card_vs_cash_spending/make_board.py [--force] [name ...]
"""
import pathlib
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"
FONTS = HERE / "fonts"

LEATHER_TILE = 1500.0              # world px covered by one leather.png (1024 px)
PAPER_TILE = 900.0                 # world px covered by one thermal.png / kraft.png (512 px)

COGNAC = np.array((150, 84, 44), np.float32)
NOTE_INK = (38, 84, 58)
NOTE_PAPER = (222, 228, 206)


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


def font(name, size):
    return ImageFont.truetype(str(FONTS / f"{name}.ttf"), int(size))


def leather(n=1024):
    from scipy.spatial import cKDTree
    rng = np.random.default_rng(178)
    pts = rng.random((5200, 2)) * n
    tree = cKDTree(pts, boxsize=n)
    yy, xx = np.mgrid[0:n, 0:n]
    q = np.stack([xx.ravel() + 0.5, yy.ravel() + 0.5], 1)
    d, _ = tree.query(q, k=2)
    f1, f2 = d[:, 0].reshape(n, n), d[:, 1].reshape(n, n)
    edge = np.clip((f2 - f1) / 2.4, 0, 1)                       # 0 on the crease between two pebbles
    h = edge ** 0.55 - 0.35 * (f1 / (f1.max() + 1e-9))          # pebbles domed, creases low
    h = h + 0.10 * pnoise(n, n, 2.0, 2.0, 3)
    # lit from the upper left: the slope toward the light brightens
    gy = (np.roll(h, -1, 0) - np.roll(h, 1, 0)) / 2
    gx = (np.roll(h, -1, 1) - np.roll(h, 1, 1)) / 2
    shade = -(gx + gy) * 2.2
    mott = 0.045 * pnoise(n, n, 3.0, 3.0, 5) + 0.035 * pnoise(n, n, 12.0, 12.0, 6) + 0.03 * pnoise(n, n, 40, 40, 7)
    k = 1 + mott + 0.20 * shade - 0.12 * (1 - edge) ** 3
    pores = rng.random((n, n)) < 0.0035
    k = np.where(pores, k * 0.72, k)
    img = COGNAC[None, None, :] * k[..., None]
    img[..., 0] *= 1 + 0.03 * pnoise(n, n, 6, 6, 9)            # a slight warm / cool drift in the dye
    return _save(np.clip(img, 0, 255).astype(np.uint8), "leather.png", "RGB")


def paper(n, base, fib_rgb, seed, name, fib=1400, mott=0.03):
    rng = np.random.default_rng(seed)
    k = 1 + mott * pnoise(n, n, 4.0, 4.0, seed) + 0.012 * pnoise(n, n, 1.0, 1.0, seed + 1)
    img = np.array(base, np.float32)[None, None, :] * k[..., None]
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), "RGB")
    d = ImageDraw.Draw(im, "RGBA")
    for _ in range(fib):                                       # fibres, wrapped across the edges
        x, y = rng.uniform(0, n, 2)
        a = rng.uniform(0, np.pi)
        L = rng.uniform(4, 16)
        dx, dy = np.cos(a) * L, np.sin(a) * L
        al = int(rng.uniform(10, 34))
        for ox in (-n, 0, n):
            for oy in (-n, 0, n):
                d.line([x + ox, y + oy, x + dx + ox, y + dy + oy], fill=fib_rgb + (al,), width=1)
    return _save(np.asarray(im), name, "RGB")


def thermal(n=512):
    return paper(n, (247, 245, 239), (150, 150, 140), 31, "thermal.png", fib=900, mott=0.012)


def kraft(n=512):
    return paper(n, (198, 157, 104), (110, 76, 40), 41, "kraft.png", fib=2200, mott=0.05)


def note(w=1024, h=436):
    S = 2
    W, H = w * S, h * S
    rng = np.random.default_rng(51)
    base = np.array(NOTE_PAPER, np.float32)[None, None, :] * (1 + 0.025 * pnoise(H, W, 6, 6, 52))[..., None]
    im = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8), "RGB").convert("RGBA")
    d = ImageDraw.Draw(im, "RGBA")
    ink = NOTE_INK
    m = 26 * S                                                 # outer margin
    b = 64 * S                                                 # the frame band
    d.rectangle([m, m, W - m, H - m], outline=ink + (230,), width=4 * S)
    d.rectangle([m + b, m + b, W - m - b, H - m - b], outline=ink + (210,), width=3 * S)
    # engine-turned lines in the frame band: two interleaved sine waves, all the way round
    for k_ in range(9):
        ph = k_ * 0.7
        amp = (b - 10 * S) / 2
        for side in range(4):
            pts = []
            N = 220
            for i in range(N + 1):
                u = i / N
                if side in (0, 2):
                    x = m + (W - 2 * m) * u
                    yc = m + b / 2 if side == 0 else H - m - b / 2
                    y = yc + amp * np.sin(u * 90 + ph) * (0.3 + 0.7 * k_ / 8)
                else:
                    y = m + (H - 2 * m) * u
                    xc = m + b / 2 if side == 1 else W - m - b / 2
                    x = xc + amp * np.sin(u * 40 + ph) * (0.3 + 0.7 * k_ / 8)
                pts.append((x, y))
            d.line(pts, fill=ink + (70,), width=S)
    # the central rosette: concentric wavy rings, a big 1
    cx, cy = W / 2, H / 2
    rx, ry = 150 * S, 128 * S
    for k_ in range(16):
        t = np.linspace(0, 2 * np.pi, 400)
        rr = 1 - k_ * 0.045 + 0.02 * np.sin(t * 24 + k_)
        d.line([(cx + rx * rr[i] * np.cos(t[i]), cy + ry * rr[i] * np.sin(t[i])) for i in range(len(t))],
               fill=ink + (80 if k_ else 220,), width=S if k_ else 3 * S)
    d.ellipse([cx - rx * 0.62, cy - ry * 0.62, cx + rx * 0.62, cy + ry * 0.62], fill=NOTE_PAPER + (255,))
    f1 = font("fig", 190 * S)
    d.text((cx, cy + 6 * S), "1", font=f1, fill=ink + (255,), anchor="mm")
    # ONE either side of the rosette, a corner 1 in each corner, a faint seal on the right
    f2 = font("lab", 64 * S)
    d.text((cx - 300 * S, cy), "ONE", font=f2, fill=ink + (235,), anchor="mm")
    d.text((cx + 300 * S, cy), "ONE", font=f2, fill=ink + (235,), anchor="mm")
    f3 = font("fig", 58 * S)
    for (x, y) in ((m + b / 2, m + b / 2), (W - m - b / 2, m + b / 2), (m + b / 2, H - m - b / 2),
                   (W - m - b / 2, H - m - b / 2)):
        d.ellipse([x - 30 * S, y - 30 * S, x + 30 * S, y + 30 * S], fill=NOTE_PAPER + (255,))
        d.text((x, y + 2 * S), "1", font=f3, fill=ink + (255,), anchor="mm")
    # wear: a soft fold line, a little grime at the edges
    arr = np.asarray(im).astype(np.float32)
    fold = np.exp(-((np.arange(W) - W * 0.5) / (3 * S)) ** 2)[None, :]
    arr[..., :3] *= (1 - 0.06 * fold)[..., None]
    yy, xx = np.mgrid[0:H, 0:W]
    e = np.minimum(np.minimum(xx, W - 1 - xx), np.minimum(yy, H - 1 - yy)) / (40.0 * S)
    arr[..., :3] *= (0.9 + 0.1 * np.clip(e, 0, 1))[..., None]
    _ = rng
    small = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGBA").resize((w, h), Image.LANCZOS)
    return _save(np.asarray(small), "note.png", "RGBA")


def card(w=1024, h=646):
    S = 2
    W, H = w * S, h * S
    r = int(0.055 * W)
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, W - 1, H - 1], radius=r, fill=255)
    yy, xx = np.mgrid[0:H, 0:W]
    base = 24 + 10 * np.clip(1 - (xx / W + yy / H) * 0.7, 0, 1) + 2.0 * pnoise(H, W, 3, 3, 61)
    sheen = 9 * np.exp(-(((xx - yy * 1.2) / W - 0.28) / 0.10) ** 2)
    v = base + sheen
    arr = np.stack([v, v, v * 1.06, np.asarray(mask, np.float32)], -1)
    im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGBA")
    d = ImageDraw.Draw(im, "RGBA")
    # chip
    cx0, cy0 = int(0.10 * W), int(0.34 * H)
    cw, ch = int(0.135 * W), int(0.19 * H)
    d.rounded_rectangle([cx0, cy0, cx0 + cw, cy0 + ch], radius=int(0.018 * W), fill=(206, 170, 96, 255),
                        outline=(150, 116, 52, 255), width=2 * S)
    for f in (0.33, 0.66):
        d.line([cx0, cy0 + ch * f, cx0 + cw, cy0 + ch * f], fill=(150, 116, 52, 255), width=2 * S)
    d.line([cx0 + cw * 0.5, cy0, cx0 + cw * 0.5, cy0 + ch * 0.33], fill=(150, 116, 52, 255), width=2 * S)
    d.line([cx0 + cw * 0.5, cy0 + ch * 0.66, cx0 + cw * 0.5, cy0 + ch], fill=(150, 116, 52, 255), width=2 * S)
    d.rounded_rectangle([cx0 + cw * 0.36, cy0 + ch * 0.36, cx0 + cw * 0.64, cy0 + ch * 0.64], radius=3 * S,
                        outline=(150, 116, 52, 255), width=2 * S)
    # contactless mark: four arcs
    ax, ay = cx0 + cw + int(0.06 * W), cy0 + ch / 2
    for i in range(4):
        rr = (0.022 + 0.020 * i) * W
        d.arc([ax - rr, ay - rr, ax + rr, ay + rr], -50, 50, fill=(200, 204, 212, 230), width=int(0.008 * W))
    # dotted digits (no number), a holder line, CREDIT
    fd = font("rcpt", int(0.062 * W))
    d.text((int(0.10 * W), int(0.70 * H)), "\u2022\u2022\u2022\u2022  \u2022\u2022\u2022\u2022  \u2022\u2022\u2022\u2022  "
           "\u2022\u2022\u2022\u2022", font=fd, fill=(196, 200, 208, 235), anchor="lm")
    fs = font("labs", int(0.040 * W))
    d.text((int(0.10 * W), int(0.86 * H)), "CARDHOLDER", font=fs, fill=(160, 164, 172, 220), anchor="lm")
    fc = font("lab", int(0.050 * W))
    d.text((int(0.92 * W), int(0.14 * H)), "CREDIT", font=fc, fill=(214, 218, 226, 240), anchor="rm")
    # the card's own edge: a hair of light on the top-left
    d.rounded_rectangle([2 * S, 2 * S, W - 2 * S, H - 2 * S], radius=r, outline=(90, 92, 100, 200), width=2 * S)
    small = im.resize((w, h), Image.LANCZOS)
    return _save(np.asarray(small), "card.png", "RGBA")


def ticket(w=1024, h=420):
    S = 2
    W, H = w * S, h * S
    rng = np.random.default_rng(71)
    base = np.array((244, 236, 214), np.float32)[None, None, :] * (1 + 0.02 * pnoise(H, W, 5, 5, 72))[..., None]
    im = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8), "RGB").convert("RGBA")
    mask = Image.new("L", (W, H), 0)
    md = ImageDraw.Draw(mask)
    md.rectangle([0, 0, W - 1, H - 1], fill=255)
    for y in np.linspace(H * 0.12, H * 0.88, 7):                # scalloped stub edge
        md.ellipse([W - 14 * S, y - 9 * S, W + 14 * S, y + 9 * S], fill=0)
    im.putalpha(mask)
    d = ImageDraw.Draw(im, "RGBA")
    green = (0, 104, 58)
    d.rectangle([0, 0, W, int(0.24 * H)], fill=green + (255,))
    fh = font("lab", int(0.15 * H))
    d.text((int(0.05 * W), int(0.12 * H)), "BOSTON CELTICS", font=fh, fill=(246, 240, 222, 255), anchor="lm")
    stub = int(0.76 * W)
    for y in range(int(0.03 * H), H, 9 * S):                   # perforation
        d.ellipse([stub - 3 * S, y, stub + 3 * S, y + 5 * S], fill=(120, 110, 90, 200))
    fl = font("labs", int(0.085 * H))
    fv = font("lab", int(0.13 * H))
    for i, lab in enumerate(("SEC", "ROW", "SEAT")):
        x = int(0.05 * W + i * 0.23 * W)
        d.text((x, int(0.36 * H)), lab, font=fl, fill=(90, 80, 64, 255), anchor="lm")
        d.line([x, int(0.56 * H), x + int(0.17 * W), int(0.56 * H)], fill=(60, 52, 40, 255), width=4 * S)
    fa = font("lab", int(0.12 * H))
    d.text((int(0.05 * W), int(0.78 * H)), "ADMIT ONE", font=fa, fill=green + (255,), anchor="lm")
    d.text((int(0.88 * W), int(0.42 * H)), "ADMIT", font=fl, fill=(90, 80, 64, 255), anchor="mm")
    d.text((int(0.88 * W), int(0.62 * H)), "ONE", font=fa, fill=green + (255,), anchor="mm")
    _ = rng
    small = im.resize((w, h), Image.LANCZOS)
    return _save(np.asarray(small), "ticket.png", "RGBA")


def shadow(n=128):
    y, x = np.mgrid[0:n, 0:n]
    r = np.hypot(x - n / 2 + 0.5, y - n / 2 + 0.5) / (n / 2)
    a = np.clip(1 - r, 0, 1) ** 2.2
    img = np.zeros((n, n, 4), np.uint8)
    img[..., 3] = (a * 255).astype(np.uint8)
    return _save(img, "shadow.png", "RGBA")


def rshadow(w=256, h=128):
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).rounded_rectangle([w * 0.18, h * 0.22, w * 0.82, h * 0.78], radius=h * 0.12, fill=255)
    m = m.filter(ImageFilter.GaussianBlur(h * 0.12))
    img = np.zeros((h, w, 4), np.uint8)
    img[..., 3] = np.asarray(m)
    return _save(img, "rshadow.png", "RGBA")


MAKERS = dict(leather=leather, thermal=thermal, kraft=kraft, note=note, card=card, ticket=ticket, shadow=shadow,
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
