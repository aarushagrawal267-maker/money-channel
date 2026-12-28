"""The textures of this film: THE CHESS HALL AFTER THE LAST ROUND (a chess tournament hall at night seen from above:
dark bottle-green felt tablecloths under warm pendant lamps, green-and-buff roll-up vinyl boards, boxwood Staunton
pawns, gold queens, white carbon scoresheets). scene.py draws the squares, the cards, the clocks, the light and every
word; this file makes the surfaces (tiled with drawImageRect, never an image shader) and the sprites.

Writes (once; --force redoes it) into assets/prep/:
  felt.png      bottle-green tablecloth felt (RGB, seamless, 1024 px = FELT_W world px): fine fibre noise, a faint
                weave, soft cloud.
  vinyl.png     a roll-up board's vinyl grain (RGB, seamless, grey around 235): multiplied over the squares.
  paper.png     scoresheet paper (RGB, seamless): off-white, fine fibres.
  pawn_up.png   a boxwood Staunton pawn seen from straight above (RGBA, 160 px = PAWN_D world px across the base):
                the base disc with a bevel, the step, the collar, the round head lit from the top-left.
  pawn_eb.png   the same in ebony (decor).
  pawn_dn.png   a boxwood pawn lying on its side, seen from above (RGBA, 256 x 128; base to the left, head right).
  pawn_red.png  the lying pawn lacquered red (the traders who lost money every year).
  queen.png     a gilded queen seen from above (RGBA, 192 px): base, collar, a coronet of eight balls, a top ball.
  coin.png      a plain steel coin seen from above (RGBA, 160 px): rim, field, no lettering.
  shadow.png    a soft round contact shadow (RGBA, 128 px); rshadow.png a soft rounded-rect shadow (RGBA, 256 x 128).

    python3 films/169_sebi_fno_0_5_percent/make_board.py [--force] [name ...]
"""
import math
import pathlib
import sys

import numpy as np
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"

FELT_W = 2048.0                     # world px covered by one felt.png
VINYL_W = 1400.0
PAPER_W = 1800.0
BOX = (236, 214, 166)               # boxwood
EBONY = (52, 40, 34)
RED_LAC = (200, 52, 42)
GILT = (246, 196, 74)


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


def felt(n=1024):
    fib = pnoise(n, n, 300.0, 300.0, 21) * 0.55 + pnoise(n, n, 120.0, 40.0, 22) * 0.25 + \
        pnoise(n, n, 40.0, 120.0, 23) * 0.25
    cloud = pnoise(n, n, 4.0, 4.0, 24)
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    weave = (np.sin(xx * 2 * math.pi / 4.0) * np.sin(yy * 2 * math.pi / 4.0)) * 0.5
    base = np.array([30, 66, 50], np.float32)
    k = 1.0 + 0.10 * fib + 0.05 * cloud + 0.03 * weave
    img = base * k[..., None]
    img += np.array([6, 5, 2], np.float32) * np.clip(pnoise(n, n, 200.0, 200.0, 25) - 1.6, 0, None)[..., None] * 3
    return _save(np.clip(img, 0, 255).astype(np.uint8), "felt.png", "RGB")


def vinyl(n=512):
    g = pnoise(n, n, 160.0, 160.0, 31) * 0.6 + pnoise(n, n, 18.0, 18.0, 32) * 0.4
    v = 238 + 9 * g
    return _save(np.clip(np.dstack([v, v, v]), 0, 255).astype(np.uint8), "vinyl.png", "RGB")


def paper(n=1024):
    f = pnoise(n, n, 260.0, 260.0, 41) * 0.5 + pnoise(n, n, 30.0, 30.0, 42) * 0.5
    base = np.array([246, 243, 234], np.float32)
    img = base * (1 + 0.018 * f)[..., None]
    rng = np.random.default_rng(43)
    for _ in range(140):                               # a few fibres
        x0, y0 = rng.uniform(0, n, 2)
        a = rng.uniform(0, math.pi)
        ln = rng.uniform(8, 30)
        for s in np.linspace(0, ln, int(ln * 2)):
            x, y = int(x0 + s * math.cos(a)) % n, int(y0 + s * math.sin(a)) % n
            img[y, x] *= 0.96
    return _save(np.clip(img, 0, 255).astype(np.uint8), "paper.png", "RGB")


def _grain(N, seed):
    return pnoise(N, N, 80.0, 8.0, seed) * 0.6 + pnoise(N, N, 20.0, 3.0, seed + 1) * 0.4


def _top_piece(N, tone, crown=False, seed=0, metal=False):
    """A turned piece seen from straight above, as an RGBA float array (N x N)."""
    yy, xx = (np.mgrid[0:N, 0:N].astype(np.float32) + 0.5) / N - 0.5
    r = np.hypot(xx, yy) / 0.5                          # 1 = the base's edge
    L = np.array([-0.45, -0.55, 0.70], np.float32)
    L /= np.linalg.norm(L)
    tone = np.array(tone, np.float32)
    img = np.zeros((N, N, 3), np.float32)
    alpha = np.clip((1.0 - r) / 0.015, 0, 1)
    # the base: a flat ring with a rounded bevel at its edge
    bev = np.clip((r - 0.80) / 0.20, 0, 1)
    nz = np.sqrt(np.clip(1 - bev ** 2, 0, 1))
    nx, ny = xx / (r * 0.5 + 1e-6) * bev, yy / (r * 0.5 + 1e-6) * bev
    lam = np.clip(nx * L[0] + ny * L[1] + nz * L[2], 0, 1)
    img[:] = tone * (0.55 + 0.5 * lam)[..., None]
    # the step: a dark groove at r 0.78 and a raised ring inside it
    img *= (1 - 0.35 * np.exp(-((r - 0.78) / 0.02) ** 2))[..., None]
    inner = r < 0.74
    img[inner] = (tone * 0.92)[None, :] * np.ones((1, 3), np.float32)
    # the collar: a disc of r 0.55 with its own edge light
    col = r < 0.56
    cb = np.clip((r - 0.44) / 0.12, 0, 1)
    nzc = np.sqrt(np.clip(1 - cb ** 2, 0, 1))
    lamc = np.clip(xx / (r * 0.5 + 1e-6) * cb * L[0] + yy / (r * 0.5 + 1e-6) * cb * L[1] + nzc * L[2], 0, 1)
    img[col] = (tone[None, :] * (0.6 + 0.55 * lamc[col])[:, None])
    img *= (1 - 0.40 * np.exp(-((r - 0.56) / 0.018) ** 2))[..., None]
    if not crown:
        # the head: a sphere of r 0.40
        hr = 0.40
        s = np.clip(r / hr, 0, 1)
        nzs = np.sqrt(np.clip(1 - s ** 2, 0, 1))
        nxs, nys = xx / (0.5 * hr), yy / (0.5 * hr)
        lam = np.clip(nxs * L[0] + nys * L[1] + nzs * L[2], 0, 1)
        spec = np.clip(nxs * L[0] + nys * L[1] + nzs * L[2], 0, 1) ** (40 if metal else 18)
        head = r < hr
        img[head] = tone[None, :] * (0.45 + 0.7 * lam[head])[:, None] + (255 * (0.55 if metal else 0.30)) * \
            spec[head][:, None]
        img *= (1 - 0.35 * np.exp(-((r - hr) / 0.02) ** 2))[..., None]
    else:
        # the coronet: eight balls on a ring, a top ball in the middle
        ring = (r > 0.26) & (r < 0.46)
        img[ring] = tone * 0.75
        for k in range(8):
            a = 2 * math.pi * k / 8
            cx, cy = 0.5 * 0.40 * math.cos(a), 0.5 * 0.40 * math.sin(a)
            rb = 0.5 * 0.12
            d = np.hypot(xx - cx, yy - cy) / rb
            m = d < 1
            nzb = np.sqrt(np.clip(1 - d ** 2, 0, 1))
            lamb = np.clip((xx - cx) / rb * L[0] + (yy - cy) / rb * L[1] + nzb * L[2], 0, 1)
            img[m] = tone[None, :] * (0.4 + 0.75 * lamb[m])[:, None] + 255 * 0.6 * (lamb[m] ** 30)[:, None]
        rb = 0.5 * 0.20
        d = r * 0.5 / rb
        m = d < 1
        nzb = np.sqrt(np.clip(1 - d ** 2, 0, 1))
        lamb = np.clip(xx / rb * L[0] + yy / rb * L[1] + nzb * L[2], 0, 1)
        img[m] = tone[None, :] * (0.4 + 0.75 * lamb[m])[:, None] + 255 * 0.6 * (lamb[m] ** 30)[:, None]
    if not metal:
        img *= (1 + 0.07 * _grain(N, 50 + seed))[..., None]
    return np.dstack([np.clip(img, 0, 255), alpha * 255])


def top_piece(name, tone, n, crown=False, metal=False, seed=0):
    S = 3
    arr = _top_piece(n * S, tone, crown, seed, metal).astype(np.uint8)
    im = Image.fromarray(arr, "RGBA").resize((n, n), Image.LANCZOS)
    return _save(np.asarray(im), name, "RGBA")


def lying(name, tone, w=256, h=128, gloss=0.30):
    """A pawn on its side seen from above: the profile r(u) along its axis (u = 0 base .. 1 head top)."""
    S = 3
    W, H = w * S, h * S
    u = (np.arange(W, dtype=np.float32) + 0.5) / W
    v = (np.arange(H, dtype=np.float32) + 0.5) / H * 2 - 1          # -1 .. 1 across
    prof = np.interp(u, [0.0, 0.02, 0.10, 0.12, 0.17, 0.21, 0.30, 0.50, 0.56, 0.58, 0.64, 0.66, 0.69],
                     [0.90, 0.98, 0.98, 0.84, 0.82, 0.62, 0.48, 0.34, 0.33, 0.52, 0.50, 0.30, 0.28])
    hc, hr = 0.835, 0.165                                             # the head sphere (in u), radius in u units
    head = np.sqrt(np.clip(hr ** 2 - (u - hc) ** 2, 0, None)) / hr * 0.62
    prof = np.where(u > 0.69, head, prof)
    prof = np.where((u > 0.66) & (u <= 0.69), np.maximum(prof, head), prof)
    R = prof[None, :]
    V = v[:, None]
    inside = np.abs(V) < R
    s = np.clip(V / np.maximum(R, 1e-3), -1, 1)
    nz = np.sqrt(np.clip(1 - s ** 2, 0, 1))
    lam = np.clip(-0.55 * s + 0.83 * nz, 0, 1)                         # lit from the top
    tone = np.array(tone, np.float32)
    img = tone[None, None, :] * (0.40 + 0.75 * lam)[..., None]
    img += 255 * gloss * (lam ** 24)[..., None]
    # grooves between the turned parts
    for gu in (0.11, 0.20, 0.575, 0.655, 0.675):
        img *= (1 - 0.35 * np.exp(-((u[None, :] - gu) / 0.006) ** 2))[..., None]
    img *= (1 + 0.06 * pnoise(H, W, 6.0, 60.0, 61))[..., None]
    alpha = np.clip((R - np.abs(V)) / 0.03, 0, 1) * 255
    arr = np.dstack([np.clip(img, 0, 255), alpha]).astype(np.uint8)
    im = Image.fromarray(arr, "RGBA").resize((w, h), Image.LANCZOS)
    return _save(np.asarray(im), name, "RGBA")


def coin(n=160):
    S = 3
    N = n * S
    yy, xx = (np.mgrid[0:N, 0:N].astype(np.float32) + 0.5) / N - 0.5
    r = np.hypot(xx, yy) / 0.5
    hi, lo = np.array([236, 232, 222], np.float32), np.array([128, 126, 120], np.float32)
    light = np.clip(0.5 - 0.9 * (xx + yy), 0, 1)
    img = lo + (hi - lo) * light[..., None]
    rim = np.clip((r - 0.84) / 0.04, 0, 1) * np.clip((1.0 - r) / 0.03, 0, 1)
    img += 34 * rim[..., None] * (0.4 + light[..., None])
    img += 22 * np.exp(-((r - 0.70) / 0.012) ** 2)[..., None] * (light[..., None] - 0.4) * 2
    img *= (1 + 0.04 * pnoise(N, N, 60.0, 60.0, 71))[..., None]
    alpha = np.clip((1.0 - r) / 0.012, 0, 1) * 255
    arr = np.dstack([np.clip(img, 0, 255), alpha]).astype(np.uint8)
    im = Image.fromarray(arr, "RGBA").resize((n, n), Image.LANCZOS)
    return _save(np.asarray(im), "coin.png", "RGBA")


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


MAKERS = dict(
    felt=felt, vinyl=vinyl, paper=paper, shadow=shadow, rshadow=rshadow, coin=coin,
    pawn_up=lambda: top_piece("pawn_up.png", BOX, 160, seed=1),
    pawn_eb=lambda: top_piece("pawn_eb.png", EBONY, 160, seed=2),
    queen=lambda: top_piece("queen.png", GILT, 192, crown=True, metal=True),
    pawn_dn=lambda: lying("pawn_dn.png", BOX),
    pawn_red=lambda: lying("pawn_red.png", RED_LAC, gloss=0.45),
)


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
