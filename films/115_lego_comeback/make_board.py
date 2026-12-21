"""The board of this film: THE WORKSHOP PEGBOARD. The back wall of a toy-maker's workshop, seen straight on under a
warm lamp: a sheet of brown tempered hardboard punched with quarter-inch holes on one-inch centres (perforated
"pegboard"), the smooth oiled face a little mottled where the oil went on thicker, a few scuffs and pencil ticks.
Everything else (hooks, the painted shadow outlines, the signwriter's paint, engraved plates, the pine boards, the
cash cabinet, the prints and pages) is drawn by scene.py.

Writes (once; --force redoes it) into assets/prep/:
  peg.png     a seamless 2048 px tile of the pegboard (scene.py draws it 4096 world px wide: 2 world px per image px).
              The holes sit on a 128 px grid at (64 + 128 i, 64 + 128 j) image px, i.e. world (128 + 256 i,
              128 + 256 j): scene.py punches the same holes through the paint (HOLE_PITCH, HOLE_R below).
  pine.png    planed pine board, grain running left-right, seamless in x (1024 x 256 px)

    python3 films/115_lego_comeback/make_board.py [--force]
"""
import pathlib
import sys

import numpy as np
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"
SKILL = HERE.parents[1] / ".claude" / "skills" / "cinematic-film" / "scripts"
N = 2048                      # pegboard tile, image px (drawn TILE world px)
TILE = 4096.0
HOLE_PITCH = 256.0            # world px between hole centres
HOLE_R = 31.0                 # world px, hole radius (1/4" hole on 1" centres)
HOLE_OFF = 128.0              # world px, first hole centre


def _noise(size, scale, seed):
    sys.path.insert(0, str(SKILL))
    from prep_assets import tile_noise
    return tile_noise(size, scale, seed)


def _save(img, name, mode="RGB"):
    PREP.mkdir(parents=True, exist_ok=True)
    out = PREP / name
    tmp = out.with_suffix(".tmp.png")
    Image.fromarray(img, mode).save(tmp)
    tmp.replace(out)                                   # atomic: render workers may call make() at once
    return out


def _blur(a, r):
    """Gaussian blur of a 2-D array, periodic (FFT), so a tile stays seamless."""
    h, w = a.shape
    fy, fx = np.fft.fftfreq(h)[:, None], np.fft.fftfreq(w)[None, :]
    g = np.exp(-2 * (np.pi * r) ** 2 * (fx ** 2 + fy ** 2))
    return np.real(np.fft.ifft2(np.fft.fft2(a) * g)).astype(np.float32)


def make_peg():
    n = N
    rng = np.random.default_rng(115)
    k = n / TILE                                       # image px per world px
    pitch, r = HOLE_PITCH * k, HOLE_R * k              # 128, 15.5 image px
    off = HOLE_OFF * k
    # the oiled hardboard face: warm brown, slow mottle where the oil soaked in, fine fibre, a faint sheen band
    base = np.array([104, 70, 44], np.float32)
    mott = 0.07 * _noise(n, 3, 1) + 0.045 * _noise(n, 9, 2) + 0.025 * _noise(n, 40, 3)
    fibre = 0.022 * _noise(n, 300, 4) + 0.012 * _noise(n, 700, 5)
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    lum = 1.0 + mott + fibre
    img = base[None, None, :] * lum[..., None]
    img *= np.array([1.0, 0.985, 0.97], np.float32)[None, None, :] + 0.03 * _noise(n, 5, 6)[..., None]
    # scuffs: a few short light scratches and darker smudges (hands, hooks being moved)
    sc = np.zeros((n, n), np.float32)
    for _ in range(70):
        x0, y0 = rng.uniform(0, n, 2)
        ang = rng.uniform(-0.5, 0.5) + (np.pi / 2 if rng.random() < 0.3 else 0)
        ln = rng.uniform(20, 90)
        for s in np.linspace(0, ln, int(ln * 2)):
            sc[int(y0 + s * np.sin(ang)) % n, int(x0 + s * np.cos(ang)) % n] += rng.uniform(0.4, 1.0)
    sc = _blur(sc, 0.7)
    img += np.array([60, 46, 34], np.float32)[None, None, :] * np.clip(sc, 0, 1.5)[..., None] * 0.35
    sm = np.clip(_noise(n, 14, 8) - 1.6, 0, None)
    img *= (1 - 0.10 * sm)[..., None]
    # the holes: a dark well (the shadowy gap behind the board), a soft darker ring where the punch pressed the face
    # in, a thin lit lip on the lower edge (lamp above) and a shadow crescent at the top inside
    cx = (xx - off) % pitch
    cy = (yy - off) % pitch
    dx = np.where(cx > pitch / 2, cx - pitch, cx)
    dy = np.where(cy > pitch / 2, cy - pitch, cy)
    d = np.sqrt(dx * dx + dy * dy)
    ring = np.exp(-((d - r * 1.25) / (r * 0.35)) ** 2)
    img *= (1 - 0.10 * ring)[..., None]
    inside = np.clip(r + 0.6 - d, 0, 1)
    well = np.array([20, 13, 9], np.float32)
    # inside the hole: darker at the top (the edge shades it), a little light at the bottom
    t = np.clip(dy / r, -1, 1)
    wellc = well[None, None, :] * (0.75 + 0.55 * np.clip(t, 0, 1))[..., None]
    img = img * (1 - inside[..., None]) + wellc * inside[..., None]
    lip = np.exp(-((d - r) / 1.3) ** 2) * np.clip(dy / r, 0, 1) ** 1.5
    img += np.array([150, 112, 78], np.float32)[None, None, :] * (0.55 * lip)[..., None]
    shade = np.exp(-((d - r) / 1.6) ** 2) * np.clip(-dy / r, 0, 1)
    img *= (1 - 0.35 * shade)[..., None]
    return _save(img.clip(0, 255).astype(np.uint8), "peg.png")


def make_pine(w=1024, h=256):
    """Planed pine: pale straw with orange-brown late-wood lines running along the board (x), a little figure."""
    rng = np.random.default_rng(7)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    # grain: straight late-wood lines at irregular spacing, each wandering a little along the board (periodic in x)
    warp = (3.0 * np.sin(2 * np.pi * xx / w + 0.7) + 1.6 * np.sin(4 * np.pi * xx / w + 2.1)
            + 0.8 * np.sin(10 * np.pi * xx / w + 0.2))
    ys = [rng.uniform(0, 6)]
    while ys[-1] < h + 40:
        ys.append(ys[-1] + rng.uniform(9, 34))
    late = np.zeros((h, w), np.float32)
    for k, y0 in enumerate(ys):
        wd = rng.uniform(1.2, 3.2)
        amp = rng.uniform(0.35, 1.0)
        ph = rng.uniform(0, 2 * np.pi)
        yk = y0 - 20 + warp * (0.6 + 0.4 * np.sin(ph)) + 1.2 * np.sin(2 * np.pi * xx / w * 2 + ph)
        late += amp * np.exp(-((yy - yk) / wd) ** 2)
    late = np.clip(late, 0, 1)
    base = np.array([230, 196, 142], np.float32)
    line = np.array([190, 126, 70], np.float32)
    img = base[None, None, :] * (1 + 0.035 * np.sin(yy / 23.0 + 0.6) + 0.02 * np.sin(xx * 2 * np.pi / w * 3))[..., None]
    img = img * (1 - 0.6 * late[..., None]) + line[None, None, :] * 0.6 * late[..., None]
    # fine pores
    pores = (rng.random((h, w)) > 0.985).astype(np.float32)
    img *= (1 - 0.08 * pores)[..., None]
    return _save(img.clip(0, 255).astype(np.uint8), "pine.png")


def make(force=False):
    jobs = {"peg.png": make_peg, "pine.png": make_pine}
    out = []
    for name, fn in jobs.items():
        p = PREP / name
        out.append(p if (p.exists() and not force) else fn())
    return out


if __name__ == "__main__":
    for p in make(force="--force" in sys.argv):
        print(p)
