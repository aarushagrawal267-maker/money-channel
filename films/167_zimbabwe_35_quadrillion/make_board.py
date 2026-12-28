"""The textures of this film: THE INSPECTION TABLE (a banknote works' steel sheet-inspection table at night under a
long cold tube light). scene.py draws the sheets, the note, the tickets, the stamp, the light and every word; this file
makes the surfaces (tiled with drawImageRect, never an image shader), the printed background of the note recreation
and a small copy of the whole note for the 350-note press sheet.

Writes (once; --force redoes it) into assets/prep/:
  steel.png     dark gunmetal inspection-table steel (RGB, seamless, 1024 px = STEEL_W world px): fine brushing along x,
                long faint scratches, oily clouds, a few dried ink smudges in banknote green and violet.
  paper.png     security paper grain (L, seamless, 512 px): fibres and a soft cloud, multiplied over every sheet.
  fibres.png    security fibres (RGBA, seamless, 512 px): short coloured hairs (red, blue) scattered in the paper.
  guill.png     a guilloche field (RGBA, seamless, 1024 px): fine interlaced sine bands, ink on transparent; scene.py
                multiplies it in a sheet's ink colour (the security-print texture of the uncut sheets).
  note_bg.png   the printed background of the Z$100 trillion note RECREATION (RGBA, 2048 x 1031 = 14.7 x 7.4 cm):
                border of microlines, two guilloche rosettes, colour wash. No picture, no portrait, no text (scene.py
                writes the note's real text on top).
  note_s.png    the whole recreation at 640 x 322 with its text (the press sheet's 350 tiles).
  shadow.png    a soft round contact shadow (RGBA, 128 px); rshadow.png a soft rounded-rect shadow (RGBA, 256 x 128).

    python3 films/167_zimbabwe_35_quadrillion/make_board.py [--force] [name ...]
"""
import math
import pathlib
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"
FONTS = HERE / "fonts"
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

STEEL_W = 2400.0                    # world px covered by one steel.png
PAPER_W = 900.0
FIBRE_W = 1100.0
GUILL_W = 1400.0
NOTE_AR = F.NOTE_W_CM / F.NOTE_H_CM # 1.986

# the recreation's inks (a schematic palette, not a colour match)
N_TEAL = (24, 104, 112)
N_GREEN = (40, 118, 74)
N_OCHRE = (196, 132, 46)
N_VIOLET = (98, 70, 128)
N_PAPER = (234, 228, 206)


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


def steel(n=1024):
    brush = pnoise(n, n, 900.0, 8.0, 11) * 0.55 + pnoise(n, n, 300.0, 2.0, 12) * 0.45   # fine streaks along x
    cloud = pnoise(n, n, 2.5, 2.5, 13)
    oil = pnoise(n, n, 5.0, 4.0, 14)
    v = 1.0 + 0.085 * brush + 0.025 * cloud
    base = np.array([50, 56, 59], np.float32)
    img = base * v[..., None]
    img += np.array([7, 9, 10], np.float32) * np.clip(oil, 0, None)[..., None] * 0.45     # oily sheen
    img -= np.array([6, 7, 7], np.float32) * np.clip(-oil, 0, None)[..., None] * 0.45
    # long faint scratches (wrap round the tile)
    rng = np.random.default_rng(15)
    sc = Image.new("L", (n * 2, n * 2), 0)
    d = ImageDraw.Draw(sc)
    for _ in range(70):
        x0, y0 = rng.uniform(0, 2 * n), rng.uniform(0, 2 * n)
        ang = rng.normal(0, 0.12) + (math.pi if rng.random() < 0.5 else 0)
        ln = rng.uniform(80, 520)
        d.line([(x0, y0), (x0 + ln * math.cos(ang), y0 + ln * math.sin(ang))], fill=int(rng.uniform(40, 110)), width=1)
    sc = np.asarray(sc.resize((n, n), Image.LANCZOS), np.float32) / 255
    img += sc[..., None] * np.array([46, 52, 54], np.float32)
    # dried ink smudges, faint
    for (cx, cy, r, rgb) in ((0.22, 0.31, 0.06, (40, 110, 80)), (0.71, 0.66, 0.05, (100, 70, 130)),
                             (0.55, 0.12, 0.035, (40, 110, 80))):
        yy, xx = np.mgrid[0:n, 0:n].astype(np.float32) / n
        dd = np.hypot(np.minimum(abs(xx - cx), 1 - abs(xx - cx)), np.minimum(abs(yy - cy), 1 - abs(yy - cy)))
        m = np.clip(1 - dd / r, 0, 1) ** 1.5 * (0.6 + 0.4 * np.clip(cloud, -1, 1))
        img = img * (1 - 0.18 * m[..., None]) + np.array(rgb, np.float32) * 0.18 * m[..., None]
    return _save(np.clip(img, 0, 255).astype(np.uint8), "steel.png", "RGB")


def paper(n=512):
    fib = pnoise(n, n, 180.0, 40.0, 21) * 0.5 + pnoise(n, n, 40.0, 180.0, 22) * 0.5
    cloud = pnoise(n, n, 4.0, 4.0, 23)
    v = 238 + 6 * fib + 6 * cloud
    return _save(np.clip(v, 0, 255).astype(np.uint8), "paper.png", "L")


def fibres(n=512):
    S = 2
    im = Image.new("RGBA", (n * S, n * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    rng = np.random.default_rng(31)
    for _ in range(46):
        x, y = rng.uniform(0, n * S), rng.uniform(0, n * S)
        rgb = (200, 40, 50) if rng.random() < 0.5 else (40, 80, 200)
        pts = []
        a = rng.uniform(0, 2 * math.pi)
        for k in range(6):
            pts.append((x, y))
            a += rng.normal(0, 0.6)
            x += math.cos(a) * 7 * S
            y += math.sin(a) * 7 * S
        for dx in (-n * S, 0, n * S):                  # wrap
            for dy in (-n * S, 0, n * S):
                d.line([(p[0] + dx, p[1] + dy) for p in pts], fill=rgb + (150,), width=S)
    im = im.resize((n, n), Image.LANCZOS)
    return _save(np.asarray(im), "fibres.png", "RGBA")


def guill(n=1024):
    """Interlaced sine bands (a guilloche field), seamless: every wave has a whole number of periods."""
    S = 2
    m = n * S
    im = Image.new("L", (m, m), 0)
    d = ImageDraw.Draw(im)
    xs = np.linspace(0, m, 721)
    for fam, (per, amp, ph0, cnt) in enumerate(((4, 0.045, 0.0, 22), (6, 0.03, 1.3, 22))):
        for k in range(cnt):
            y0 = (k + 0.5 * fam) * m / cnt
            ph = ph0 + k * 0.45
            ys = y0 + amp * m * np.sin(2 * np.pi * per * xs / m + ph) + 0.4 * amp * m * np.sin(2 * np.pi * 2 * per * xs / m - ph)
            for dy in (-m, 0, m):
                d.line(list(zip(xs, ys + dy)), fill=255, width=S + 1)
    im = im.resize((n, n), Image.LANCZOS).filter(ImageFilter.GaussianBlur(0.4))
    a = np.asarray(im, np.float32)
    arr = np.dstack([np.zeros((n, n, 3), np.float32), a * 0.9]).astype(np.uint8)
    return _save(arr, "guill.png", "RGBA")


def rosette(d, cx, cy, R, rgb, a=200, k=11, lines=26, w=2):
    """A guilloche rosette: epitrochoid-like closed curves, rotated copies."""
    for j in range(lines):
        ph = 2 * math.pi * j / lines
        pts = []
        for i in range(721):
            t = 2 * math.pi * i / 720
            r = R * (0.62 + 0.30 * math.sin(k * t + ph) + 0.08 * math.sin(3 * k * t - 2 * ph))
            pts.append((cx + r * math.cos(t), cy + r * math.sin(t)))
        d.line(pts, fill=rgb + (a,), width=w)


def note_bg(w=2048):
    h = int(round(w / NOTE_AR))
    S = 2
    W, H = w * S, h * S
    im = Image.new("RGBA", (W, H), N_PAPER + (255,))
    # colour wash: teal on the left fading to ochre on the right, a violet band at the bottom
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    u = xx / W
    wash = np.zeros((H, W, 3), np.float32) + np.array(N_PAPER, np.float32)
    k1 = np.clip(1 - u / 0.55, 0, 1)[..., None] * 0.30
    k2 = np.clip((u - 0.45) / 0.55, 0, 1)[..., None] * 0.26
    wash = wash * (1 - k1 - k2) + np.array(N_TEAL, np.float32) * k1 + np.array(N_OCHRE, np.float32) * k2
    im = Image.fromarray(np.dstack([wash, np.full((H, W), 255, np.float32)]).astype(np.uint8), "RGBA")
    d = ImageDraw.Draw(im, "RGBA")
    # fine horizontal microlines over everything
    for y in range(0, H, 6 * S):
        d.line([(0, y), (W, y)], fill=N_TEAL + (26,), width=1)
    # rosettes: a big one at the left (the watermark area), a smaller one right of centre
    rosette(d, int(0.16 * W), int(0.52 * H), 0.30 * H, N_TEAL, 95, k=12, lines=30, w=S)
    rosette(d, int(0.16 * W), int(0.52 * H), 0.17 * H, N_GREEN, 110, k=8, lines=20, w=S)
    rosette(d, int(0.82 * W), int(0.50 * H), 0.27 * H, N_OCHRE, 95, k=10, lines=28, w=S)
    rosette(d, int(0.82 * W), int(0.50 * H), 0.14 * H, N_VIOLET, 95, k=7, lines=18, w=S)
    # border: a double frame of microline waves
    m = int(0.035 * H)
    for i, rgb in enumerate((N_TEAL, N_GREEN)):
        o = m + i * int(0.018 * H)
        d.rectangle([o, o, W - o, H - o], outline=rgb + (210,), width=2 * S)
    xs = np.linspace(0, W, 900)
    for j, rgb in enumerate((N_TEAL, N_VIOLET)):
        for yb in (int(0.085 * H), int(0.915 * H)):
            ys = yb + 0.012 * H * np.sin(2 * np.pi * 60 * xs / W + j * 1.6)
            d.line(list(zip(xs, ys)), fill=rgb + (160,), width=S)
    im = im.resize((w, h), Image.LANCZOS)
    return _save(np.asarray(im), "note_bg.png", "RGBA")


def _font(name, size):
    return ImageFont.truetype(str(FONTS / f"{name}.ttf"), size)


def note_s(w=640):
    """The full recreation (background + its real text) at thumbnail size: the press sheet's tiles."""
    if not (PREP / "note_bg.png").exists():
        note_bg()
    bg = Image.open(PREP / "note_bg.png").convert("RGBA")
    h = int(round(w / NOTE_AR))
    S = 3
    im = bg.resize((w * S, h * S), Image.LANCZOS)
    d = ImageDraw.Draw(im)
    W, H = im.size
    ink = (22, 60, 66, 255)
    lay = note_layout(W, H)
    for (txt, x, y, size, font, rgb, anchor) in lay:
        d.text((x, y), txt, font=_font(font, int(size)), fill=rgb, anchor=anchor)
    im = im.resize((w, h), Image.LANCZOS)
    return _save(np.asarray(im), "note_s.png", "RGBA")


def note_layout(W, H):
    """Text on the recreation, in note px (W x H): (text, x, y, size, font, rgba, PIL anchor). scene.py uses the same
    fractions for its vector text, so both copies match."""
    ink = (20, 58, 64, 255)
    red = (150, 40, 36, 255)
    return [
        (F.NOTE_TOP, 0.50 * W, 0.235 * H, 0.090 * H, "eng", ink, "ms"),
        (F.NOTE_FIG, 0.50 * W, 0.550 * H, 0.215 * H, "fig", ink, "ms"),
        (F.NOTE_WORDS, 0.50 * W, 0.685 * H, 0.072 * H, "eng", red, "ms"),
        (F.NOTE_PROMISE, 0.50 * W, 0.775 * H, 0.046 * H, "eng", ink, "ms"),
        (F.NOTE_PLACE + "  " + F.NOTE_YEAR, 0.08 * W, 0.885 * H, 0.050 * H, "eng", ink, "ls"),
        (F.NOTE_FIG, 0.92 * W, 0.885 * H, 0.075 * H, "fig", ink, "rs"),
    ]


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


MAKERS = dict(steel=steel, paper=paper, fibres=fibres, guill=guill, note_bg=note_bg, note_s=note_s, shadow=shadow,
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
    print("made:", ", ".join(sorted(p.name for p in PREP.glob("*.png"))))
