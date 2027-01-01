"""(stage 4) Is each U board off frame while its payoff is being painted? python3 ucheck44.py PROJECT
For chapters 1-6: from PayoffBoard.t_in to t_in + 1.60 (three lines typed + the underline) it reports the largest share of the
board (3600 x 1500 at the U bay) inside the 1920x1080 frame, and when the camera lands (first time the whole board is in frame)."""
import io, contextlib, math, sys, pathlib
proj = pathlib.Path(sys.argv[1]).resolve()
ROOT = pathlib.Path("/home/user/money-channel")
sys.path.insert(0, str(ROOT / ".claude/skills/cinematic-film/scripts"))
import render
with contextlib.redirect_stdout(io.StringIO()):
    film, r, doc = render.make(proj, "1920x1080")
ctx = film.ctx
W, H, S = 1920, 1080, 1920 / 3840.0


def share(t, x, y, w=3600.0, h=1500.0):
    cx, cy, z, rot = film.camera(t)
    k = z * S
    x0, x1 = W / 2 + k * (x - w / 2 - cx), W / 2 + k * (x + w / 2 - cx)
    y0, y1 = H / 2 + k * (y - h / 2 - 80 - cy), H / 2 + k * (y + h / 2 - 80 - cy)
    ix = max(0.0, min(x1, W) - max(x0, 0)); iy = max(0.0, min(y1, H) - max(y0, 0))
    return ix * iy / ((x1 - x0) * (y1 - y0))


for ch in range(1, 7):
    m = ctx.marks[ch]
    ux, uy = ctx.ulabel(ch)
    t = m.t_in; mx = 0.0; tm = None
    while t <= m.t_in + 1.60:
        s = share(t, ux, uy); mx = max(mx, s)
        t += 1 / 30
    t = m.t_in
    while t < m.t_in + 6:
        if share(t, ux, uy) > 0.999:
            tm = t; break
        t += 1 / 30
    print(f"U{ch}: painted from {m.t_in:.2f} to {m.t_in + 1.6:.2f}; largest share in frame while painting {mx:.3f}; whole in frame from {tm}")
