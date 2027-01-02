"""(L045 copy of L044's clear44: items.Tape / StackTape / DashBlock (their unrolled length), TileGrid and SteelRule (stage 3), the TapeMeasure blade and case, and CarTop count as bars; L045 cap heights) Clearance check between separate groups (what checks43's OVER misses): python3 clear43.py PROJECT T0 T1 [step] [px]
At every sampled hold time (as checks43), each visible text box is mapped to the 1920x1080 frame and checked for:
  NEAR  : two texts from different items whose anchors differ (different left, centre and right x: not lines of one block):
          side by side or diagonal closer than `px` (default 24) at 1080p; one above the other closer than px / 2 (a designed
          stack of notes keeps about 14 px); on one baseline (pieces of one phrase) closer than 8 px
  BAR   : a text closer than px / 2 to a bar or bin (JuteBar, FlatBar, GrainBin, PairBars bars), or crossing it; a text whose
          centre lies over the bar itself (its own value label) is skipped
  LINE  : a text box (grown by 6 px) crossed by a long solid chart line (Rule or ChalkPath segment longer than 600 world px:
          axes, baselines, paths); dashed grid lines and short marks (strikes, underlines) are not counted
Prints one line per finding (deduplicated) and a summary."""
import io, contextlib, math, sys, pathlib
sys.argv += [] if len(sys.argv) > 4 else []
proj = pathlib.Path(sys.argv[1]).resolve()
T0, T1 = float(sys.argv[2]), float(sys.argv[3])
step = float(sys.argv[4]) if len(sys.argv) > 4 else 0.25
PX = float(sys.argv[5]) if len(sys.argv) > 5 else 24.0
sys.argv = sys.argv[:4] + ["0.25"]
ROOT = pathlib.Path("/home/user/money-channel")
sys.path.insert(0, str(ROOT / ".claude/skills/cinematic-film/scripts"))
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import render
with contextlib.redirect_stdout(io.StringIO()):
    film, r, doc = render.make(proj, "1920x1080")
import kit
import items as IT
res = r.res
W, H = 1920, 1080
S = W / 3840.0
CAPS = {"cond": 0.697, "condb": 0.697, "condx": 0.697, "label": 0.697, "labelm": 0.697, "hand": 0.702, "fig": 0.696, "head": 0.700, "display": 0.700, "mono": 0.650, "monob": 0.650, "serif": 0.712, "serifb": 0.712}   # L045 fonts: Hanken Grotesk, Mansalva, Staatliches, Stick No Bills, Sometype Mono, Old Standard TT (cap height / em)


def texts(t):
    out = []
    for it in film.items:
        if not it.visible(t) or t < it.t_in:
            continue
        try:
            if it.fade(t) <= 0.05:
                continue
        except Exception:
            pass
        if isinstance(it, (kit.Num, kit.Txt)):
            s = it.text(it.value) if isinstance(it, kit.Num) else it.text
            size = it._size(res); w = it.width(res)
            x0 = it.x - w / 2 if it.align == "center" else it.x - w if it.align == "right" else it.x
            out.append((it, s, x0, it.y - CAPS.get(it.font, 0.697) * size, x0 + w, it.y))
        elif hasattr(it, "texts_for_check") and t >= it.t_in + 0.6 and not (getattr(it, "type_out", None) is not None and t >= it.type_out):
            try:
                tt = it.texts_for_check(res, t=t)
            except TypeError:
                tt = it.texts_for_check(res)
            for (s, size, font, (x, y)) in tt:
                if s:
                    w = kit.text_width(res, s, size, font, 0.04)
                    out.append((it, s, x - w / 2, y - CAPS.get(font, 0.697) * size, x + w / 2, y))
    return out


def bars(t):
    out = []
    for it in film.items:
        if not it.visible(t) or t < it.t_in:
            continue
        n = type(it).__name__
        if n in ("Tape", "StackTape", "DashBlock"):                        # (L045) floor tape: its unrolled length (stage 3: stacks, blocks)
            R = it.bar_rect(t)
            if R.width() > 2:
                out.append((it, R.left(), R.top(), R.right(), R.bottom()))
            continue
        if n == "TapeMeasure":                                             # (L045) the blade (its own labels sit on it) and the case
            from items import _keyed
            ev_ = _keyed(it.ext, t)
            out.append((it, it.x0 - 40, it.y - it.h / 2, it.x_at(ev_) + it.tail * ev_ / it.vmax, it.y + it.h / 2))
            out.append((it, it.x0 - 450, it.y - 190, it.x0 - 70, it.y + 190))
            continue
        if n == "TileGrid":                                                # (L045 stage 3) the 10 x 10 tile grids
            x0, y0, x1, y1 = it.box()
            out.append((it, x0, y0, x1, y1))
            continue
        if n == "SteelRule":                                               # (L045 stage 3) the steel rule (its own labels sit on it)
            R = it.rect()
            out.append((it, R.left(), R.top(), R.right(), R.bottom()))
            continue
        if n == "CarTop":                                                  # (L045) a generic car
            x_, y_, _a = it.pos(t)
            out.append((it, x_ - it.L / 2, y_ - it.L * 0.25, x_ + it.L / 2, y_ + it.L * 0.25))
            continue
        if n == "JuteBar":
            out.append((it, it.x - it.w / 2, it.base - it.h, it.x + it.w / 2, it.base))
        elif n == "FlatBar":
            out.append((it, it.x0, it.y - it.h / 2, it.x0 + it.length, it.y + it.h / 2))
        elif n == "Trough":                                                # (L044) the price troughs
            out.append((it, it.x - it.w / 2 - 30, it.top_y(it.inner) - 30, it.x + it.w / 2 + 30, it.base + 30))
        elif n == "PanGrid":                                               # (L044 stage 3) the pan grid counts as a bar
            x0, y0, x1, y1 = it.box()
            out.append((it, x0 - 10, y0 - 10, x1 + 10, y1 + 10))
        elif n == "CementBags" and t >= it.t_drop:                         # (L044 stage 3) the rows of bags
            xs = [it.pos(i)[0] for i in range(it.nb)]; ys = [it.pos(i)[1] for i in range(it.nb)]
            out.append((it, min(xs) - it.bw / 2, min(ys) - it.bh / 2, max(xs) + it.bw / 2, max(ys) + it.bh / 2))
        elif n == "GrainBin":
            out.append((it, it.x - it.w / 2 - 34, it.top_y(it.top_units) - 34, it.x + it.w / 2 + 34, it.base + 34))
        elif n == "PairBars":
            for (x, d, rr) in it.pairs:
                out.append((it, x - it.bw - 6, it.top_y(max(d, rr)), x + it.bw + 6, it.base))
    return out


def lines(t):
    out = []
    for it in film.items:
        if not it.visible(t) or t < it.t_in:
            continue
        n = type(it).__name__
        if n in ("Rule", "Arrow") and not it.dash:
            (x0, y0), (x1, y1) = it.a, it.b
            if math.hypot(x1 - x0, y1 - y0) > 600:
                out.append((it, [(x0, y0), (x1, y1)]))
        elif n == "ChalkPath":
            out.append((it, list(it.pts)))
    return out


def to_screen(cam, x, y):
    cx, cy, z, rot = cam
    k = z * S
    a = math.radians(rot)
    dx, dy = x - cx, y - cy
    return W / 2 + k * (dx * math.cos(a) - dy * math.sin(a)), H / 2 + k * (dx * math.sin(a) + dy * math.cos(a))


def box(cam, x0, y0, x1, y1):
    pts = [to_screen(cam, x, y) for x, y in ((x0, y0), (x1, y0), (x0, y1), (x1, y1))]
    return min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts)


def gap(a, b):
    dx = max(0.0, max(a[0], b[0]) - min(a[2], b[2]))
    dy = max(0.0, max(a[1], b[1]) - min(a[3], b[3]))
    return math.hypot(dx, dy)


def seg_hits(bx, p, q):
    """does segment p-q cross box bx (x0, y0, x1, y1)? (sampled)"""
    for k in range(21):
        u = k / 20
        x, y = p[0] + (q[0] - p[0]) * u, p[1] + (q[1] - p[1]) * u
        if bx[0] <= x <= bx[2] and bx[1] <= y <= bx[3]:
            return True
    return False


found = {}
n_t = 0
t = T0
while t <= T1:
    if film.screen_speed(t) > 3.0:
        t += step; continue
    n_t += 1
    cam = film.camera(t)
    tb = []
    for (it, s, x0, y0, x1, y1) in texts(t):
        b = box(cam, x0, y0, x1, y1)
        if b[2] < 0 or b[0] > W or b[3] < 0 or b[1] > 0.80 * H:
            continue
        tb.append((it, s, b, (x0, (x0 + x1) / 2, x1)))
    for i in range(len(tb)):
        for j in range(i + 1, len(tb)):
            a, b = tb[i], tb[j]
            if a[0] is b[0]:
                continue
            if min(abs(a[3][k] - b[3][k]) for k in range(3)) < 40:       # lines of one block (same left / centre / right)
                continue
            g = gap(a[2], b[2])
            xo = min(a[2][2], b[2][2]) - max(a[2][0], b[2][0]) > 0          # one above the other
            same_row = abs(a[2][3] - b[2][3]) < 8                          # one baseline: pieces of one phrase
            lim = 8.0 if same_row else (12.0 if xo else PX)
            if g < lim:
                found.setdefault(("NEAR", id(a[0]), a[1], id(b[0]), b[1]), (t, f"{a[1]!r} x {b[1]!r}: {g:.0f} px"))
    for (bi, x0, y0, x1, y1) in bars(t):
        bb = box(cam, x0, y0, x1, y1)
        for (it, s, b, anc) in tb:
            if x0 <= anc[1] <= x1:                                          # its own label (over the bar)
                continue
            g = gap(b, bb)
            if g < PX / 2:
                found.setdefault(("BAR", id(it), s, id(bi)), (t, f"{s!r} x {type(bi).__name__}: {g:.0f} px"))
    for (li, pts) in lines(t):
        sp = [to_screen(cam, x, y) for x, y in pts]
        for (it, s, b, anc) in tb:
            if it is li:
                continue
            bx = (b[0] - 6, b[1] - 6, b[2] + 6, b[3] + 6)
            if any(seg_hits(bx, p, q) for p, q in zip(sp, sp[1:])):
                found.setdefault(("LINE", id(it), s, id(li)), (t, f"{s!r} x {type(li).__name__}"))
    t += step
for kk in sorted(found, key=lambda q: found[q][0]):
    tt, msg = found[kk]
    print(f"{kk[0]:5s} t={tt:7.2f}  {msg}")
print(f"checked {n_t} hold times between {T0} and {T1}: {len(found)} findings (clearance {PX:.0f} px)")
