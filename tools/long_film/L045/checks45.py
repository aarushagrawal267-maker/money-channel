"""(L045 copy of L044's checks44: per-font cap heights of the L045 fonts; the 74 % line.) Layout checks on the film's own items (no rendering): python3 checks.py PROJECT T0 T1 [step] [maxspeed]
For every sampled time where the camera holds (screen speed < maxspeed), every visible text item (kit Txt / LitTxt /
Num, LabelMark lines) is mapped to the 1920x1080 frame and checked:
  EDGE  : text closer than 5 % to the left / right edge, or 7 % to the top (or cut by the frame)
  LOW   : readable text below the 74 % line (the captions' band)
  SMALL : cap height under 20 px at 1080p
  OVER  : two texts overlap
Prints one line per finding (deduplicated by item) and a summary."""
import io, contextlib, math, os, sys, pathlib
proj = pathlib.Path(sys.argv[1]).resolve()
T0, T1 = float(sys.argv[2]), float(sys.argv[3])
step = float(sys.argv[4]) if len(sys.argv) > 4 else 0.25
maxspeed = float(sys.argv[5]) if len(sys.argv) > 5 else 3.0
ROOT = pathlib.Path("/home/user/money-channel")
sys.path.insert(0, str(ROOT / ".claude/skills/cinematic-film/scripts"))
import render
with contextlib.redirect_stdout(io.StringIO()):
    film, r, doc = render.make(proj, "1920x1080")
import kit
res = r.res
W, H = 1920, 1080
S = W / 3840.0
CAPS = {"cond": 0.697, "condb": 0.697, "condx": 0.697, "label": 0.697, "labelm": 0.697, "hand": 0.702, "fig": 0.696, "head": 0.700, "display": 0.700, "mono": 0.650, "monob": 0.650, "serif": 0.712, "serifb": 0.712}   # L045 fonts: Hanken Grotesk, Mansalva, Staatliches, Stick No Bills, Sometype Mono, Old Standard TT (cap height / em)
CAP = 0.697


def _tfc(it, res, t):
    """(stage 2) items whose texts move (Slip, StepLabel, FaceCard ...) take the time: texts_for_check(res, t)"""
    try:
        return it.texts_for_check(res, t=t)
    except TypeError:
        return it.texts_for_check(res)


def texts(t):
    out = []
    for it in film.items:
        if not it.visible(t) or t < it.t_in:
            continue
        try:
            a = it.fade(t)
        except Exception:
            a = 1.0
        if a <= 0.05:
            continue
        if isinstance(it, kit.Num):
            s = it.text(it.value)
            size = it._size(res)
            w = it.width(res)
            x0 = it.x - w / 2 if it.align == "center" else it.x - w if it.align == "right" else it.x
            out.append((it, s, x0, it.y - CAPS.get(it.font, CAP) * size, x0 + w, it.y, size * CAPS.get(it.font, CAP) / CAP))
        elif isinstance(it, kit.Txt):
            size = it._size(res)
            w = it.width(res)
            x0 = it.x - w / 2 if it.align == "center" else it.x - w if it.align == "right" else it.x
            out.append((it, it.text, x0, it.y - CAPS.get(it.font, CAP) * size, x0 + w, it.y, size * CAPS.get(it.font, CAP) / CAP))
        elif hasattr(it, "texts_for_check") and t >= it.t_in + 0.6 and not (getattr(it, "type_out", None) is not None
                                                                         and t >= it.type_out):   # (stage 4) its type faded
            for (s, size, font, (x, y)) in _tfc(it, res, t):
                if not s:
                    continue
                w = kit.text_width(res, s, size, font, 0.04)
                out.append((it, s, x - w / 2, y - CAPS.get(font, CAP) * size, x + w / 2, y, size * CAPS.get(font, CAP) / CAP))
    return out


def to_screen(cam, x, y):
    cx, cy, z, rot = cam
    k = z * S
    a = math.radians(rot)
    dx, dy = x - cx, y - cy
    return W / 2 + k * (dx * math.cos(a) - dy * math.sin(a)), H / 2 + k * (dx * math.sin(a) + dy * math.cos(a))


found = {}
n_t = 0
t = T0
while t <= T1:
    if film.screen_speed(t) > maxspeed:
        t += step; continue
    n_t += 1
    cam = film.camera(t)
    k = cam[2] * S
    boxes = []
    for (it, s, x0, y0, x1, y1, size) in texts(t):
        pts = [to_screen(cam, x, y) for x, y in ((x0, y0), (x1, y0), (x0, y1), (x1, y1))]
        sx0, sx1 = min(p[0] for p in pts), max(p[0] for p in pts)
        sy0, sy1 = min(p[1] for p in pts), max(p[1] for p in pts)
        if sx1 < 0 or sx0 > W or sy1 < 0 or sy0 > H:
            continue
        # hidden under the caption mask (BoardBand at 80 %): ignore what lies wholly under it
        if sy0 > 0.80 * H:
            continue
        cap = CAP * size * k
        key = (id(it), s)
        def flag(kind, msg):
            found.setdefault((kind,) + key, (t, msg))
        if sx0 < 0.05 * W or sx1 > 0.95 * W or sy0 < 0.07 * H:
            flag("EDGE", f"{s!r} x {sx0 / W:.3f}-{sx1 / W:.3f} y {sy0 / H:.3f}")
        if sy1 > 0.74 * H:
            flag("LOW", f"{s!r} bottom at {sy1 / H:.3f}")
        if cap < 20:
            flag("SMALL", f"{s!r} cap {cap:.1f} px")
        boxes.append((key, s, sx0, sy0, sx1, sy1))
    for i in range(len(boxes)):
        for j in range(i + 1, len(boxes)):
            a, b = boxes[i], boxes[j]
            ix = min(a[4], b[4]) - max(a[2], b[2]); iy = min(a[5], b[5]) - max(a[3], b[3])
            if ix > 2 and iy > 2:
                found.setdefault(("OVER", a[0], b[0]), (t, f"{a[1]!r} x {b[1]!r}"))
    t += step
for kk in sorted(found, key=lambda q: found[q][0]):
    tt, msg = found[kk]
    print(f"{kk[0]:5s} t={tt:7.2f}  {msg}")
print(f"checked {n_t} hold times between {T0} and {T1}: {len(found)} findings")
