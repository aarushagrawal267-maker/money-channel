"""The log pile: 500 logs, one per company, the AREA of each log's end = its weight in the index.

  python3 films/119_sp500_top10/stack.py [--force] [--png out.png]     -> assets/prep/stack.json (+ a preview)

What is to scale and what is not (said on screen and in the description):
  - the ten biggest logs: each end's area is the company's weight (facts.TOP10, SPY holdings, Nov 30, 2026);
  - the 490 others: their TOTAL area is their total weight (100% - top 10 - ~0.13% cash), and the 237 smallest of them
    add up to facts.SMALLEST_SUM; no. 11 is facts.NEXT and no. 263 is SMALLEST_PLUS1_SUM - SMALLEST_SUM.
    Between those anchors each log's own size is ILLUSTRATIVE (a smooth curve solved to hit the sums), because the
    old research kept only these totals, not all 490 weights.

The pile is built like a real one: the ten big logs are dropped first at chosen places, then the others, biggest
first, each dropped where it lands lowest (gravity, no rolling), between the rack's two stanchions. The equal-weight
cord (line 2: all 500 the same size, same total area) is a hex stack from the floor up; every log is given a place in
it near its own place in the pile, so the morph between the two is short."""
import json
import math
import pathlib
import sys

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F                                                                # noqa: E402

OUT = HERE / "assets" / "prep" / "stack.json"
W_IN = 3600.0                  # inside width of the rack, world px
RHO = 0.745                    # share of the pile's rectangle the log ends fill (sets the area scale)
H_GOAL = 3250.0                # the pile's height we aim the area scale at
GAP = 6.0                      # bark to bark

# the ten, dropped in this order at these x (fraction of W_IN): Nvidia, Apple, Microsoft on the floor; Alphabet,
# Amazon, Broadcom, Meta in a block over Apple and Microsoft (line 7, first half); Tesla, Eli Lilly, Berkshire on top
# of that block (line 7, second half), so the camera climbs a short way between the two groups
PLACE = [("Apple", 0.135), ("Nvidia", 0.43), ("Microsoft", 0.835),
         ("Alphabet", 0.62), ("Amazon", 0.905), ("Broadcom", 0.43), ("Meta", 0.76),
         ("Tesla", 0.52), ("Eli Lilly", 0.66), ("Berkshire Hathaway", 0.80)]


def others():
    """490 illustrative weights, ranks 11..500, that hit the sourced anchors exactly."""
    def curve(n, w0, w1, total):
        u = np.linspace(0, 1, n)
        lo, hi = 0.02, 50.0
        for _ in range(200):
            g = math.sqrt(lo * hi)
            w = np.exp(math.log(w0) + (math.log(w1) - math.log(w0)) * u ** g)
            if w.sum() > total:
                hi = g
            else:
                lo = g
        w *= total / w.sum()                 # exact sum (a tiny rescale; the end points move by < 0.1%)
        return w
    mid = curve(252, F.NEXT, F.R263 * 1.012, F.MID253)         # ranks 11..262
    small = curve(237, F.R263 * 0.995, 0.006, F.SMALLEST_SUM)  # ranks 264..500
    w = np.concatenate([mid, [F.R263], small])
    assert len(w) == 490 and abs(w[0] - F.NEXT) / F.NEXT < 0.002 and np.all(np.diff(w) <= 1e-12)
    assert abs(w.sum() - F.OTHER490) < 1e-6 and abs(w[-237:].sum() - F.SMALLEST_SUM) < 1e-6
    assert abs(w[-238:].sum() - F.SMALLEST_PLUS1_SUM) < 1e-6 and w.max() < min(F.TOP10.values())
    return w


def drop(xs, r, P, floor):
    """Landing y (centre, y down) of a circle of radius r dropped at each x in xs onto circles P = (x, y, r)."""
    y = np.full(len(xs), floor - r)
    if len(P):
        P = np.asarray(P)
        dx = xs[:, None] - P[None, :, 0]
        rr = r + P[None, :, 2] + GAP
        hit = np.abs(dx) < rr
        yc = np.where(hit, P[None, :, 1] - np.sqrt(np.clip(rr ** 2 - dx ** 2, 0, None)), np.inf)
        y = np.minimum(y, yc.min(axis=1))
    return y


def build():
    w_top = np.array(list(F.TOP10.values()))
    w_oth = others()
    K = RHO * W_IN * H_GOAL / (w_top.sum() + w_oth.sum())          # world px^2 of log end per weight %
    rad = lambda w: math.sqrt(K * w / math.pi)                       # noqa: E731
    floor = H_GOAL + 400.0
    P, logs = [], []
    names = list(F.TOP10)
    for name, fx in PLACE:
        r = rad(F.TOP10[name])
        x = min(max(fx * W_IN, r), W_IN - r)
        y = float(drop(np.array([x]), r, P, floor)[0])
        P.append((x, y, r))
        logs.append(dict(name=name, rank=names.index(name) + 1, w=F.TOP10[name], r=r, x=x, y=y))
    rng = np.random.default_rng(500)
    # the others, biggest first, each pushed into the lowest gap it fits (they fill the hollows under the big ones)
    step = 7.0
    gx, gy = np.meshgrid(np.arange(step / 2, W_IN, step), np.arange(-1200.0, floor, step))
    gx = (gx + rng.uniform(-2.5, 2.5, gx.shape)).ravel()
    gy = (gy + rng.uniform(-2.5, 2.5, gy.shape)).ravel()
    clear = np.minimum(np.minimum(gx, W_IN - gx), floor - gy)
    for (x, y, r) in P:
        clear = np.minimum(clear, np.hypot(gx - x, gy - y) - r)
    for k, w in enumerate(w_oth):
        r = rad(w)
        ok = np.flatnonzero(clear >= r + GAP)
        assert len(ok), ("no room for log", k, r)
        ymax = gy[ok].max()
        best = ok[gy[ok] >= ymax - 3.0]
        i = int(rng.choice(best))
        x, y = float(gx[i]), float(gy[i])
        P.append((x, y, r))
        clear = np.minimum(clear, np.hypot(gx - x, gy - y) - r)
        logs.append(dict(name=None, rank=11 + k, w=float(w), r=r, x=x, y=y))
    top = min(l["y"] - l["r"] for l in logs)
    for l in logs:                                                   # y = 0 at the pile's highest bark, floor at H
        l["y"] -= top
    H = floor - top
    # ---- the equal-weight cord: 500 equal ends, same total area, hex rows from the floor up
    re = math.sqrt(sum(l["r"] ** 2 for l in logs) / len(logs))
    pitch = 2 * re + GAP
    per = int((W_IN - 2 * re) // pitch) + 1
    slots = []
    row = 0
    while len(slots) < len(logs):
        off = 0 if row % 2 == 0 else pitch / 2
        n = per if row % 2 == 0 else per - 1
        n = min(n, len(logs) - len(slots))
        x0 = (W_IN - ((n - 1) * pitch)) / 2
        for i in range(n):
            slots.append((x0 + i * pitch, H - re - row * pitch * math.sqrt(3) / 2, row))
        row += 1
    slots = slots[:len(logs)]
    order = sorted(range(len(logs)), key=lambda i: -logs[i]["y"])   # bottom of the pile first
    k = 0
    for rr in range(row):
        sl = [s for s in slots if s[2] == rr]
        grp = sorted(order[k:k + len(sl)], key=lambda i: logs[i]["x"])
        for i, s in zip(grp, sorted(sl)):
            logs[i]["xe"], logs[i]["ye"] = s[0], s[1]
        k += len(sl)
    for i, l in enumerate(logs):
        l["sprite"] = f"fresh_{l['rank'] % 6}" if l["name"] else f"old_{int(rng.integers(0, 8))}"
        l["rot"] = float(rng.uniform(0, 360))
        l["delay"] = float(rng.uniform(0, 1))
    # ---- the bundle (line 10): the 237 smallest logs strapped together, packed tight around a centre, biggest first
    small = sorted(logs, key=lambda l: l["w"])[:F.N_SMALLEST]
    assert abs(sum(l["w"] for l in small) - F.SMALLEST_SUM) < 1e-6
    a_s = sum(l["r"] ** 2 for l in small)
    R0 = math.sqrt(a_s / 0.80) * 1.08
    st2 = 3.0
    bx, by = np.meshgrid(np.arange(-R0, R0, st2), np.arange(-R0, R0, st2))
    bx, by = bx.ravel(), by.ravel()
    keep = np.hypot(bx, by) < R0
    bx, by = bx[keep], by[keep]
    bclear = np.full(len(bx), np.inf)
    dist0 = np.hypot(bx, by)
    bundle = []
    for l in sorted(small, key=lambda l: -l["r"]):
        r = l["r"]
        ok = np.flatnonzero(bclear >= r + 2.0)
        assert len(ok), "bundle: no room"
        i = ok[np.argmin(dist0[ok] + rng.uniform(0, 1.5, len(ok)))]
        x, y = float(bx[i]), float(by[i])
        bundle.append(dict(x=x, y=y, r=r, sprite=l["sprite"], rot=l["rot"]))
        bclear = np.minimum(bclear, np.hypot(bx - x, by - y) - r)
    bR = max(math.hypot(b["x"], b["y"]) + b["r"] for b in bundle)
    out = dict(W=W_IN, H=H, K=K, r_eq=re, rows_eq=row, logs=logs, bundle=bundle, bundle_R=bR,
               area_top10=sum(math.pi * l["r"] ** 2 for l in logs if l["name"]),
               area_all=sum(math.pi * l["r"] ** 2 for l in logs),
               area_small237=sum(math.pi * l["r"] ** 2 for l in sorted(logs, key=lambda l: l["w"])[:237]))
    # the picture keeps the sourced ratios
    assert abs(out["area_top10"] / out["area_all"] - F.top10 / (F.top10 + F.OTHER490)) < 1e-9
    a_apple = math.pi * [l for l in logs if l["name"] == "Apple"][0]["r"] ** 2
    assert abs(out["area_small237"] / a_apple - F.SMALLEST_SUM / F.TOP10["Apple"]) < 1e-9
    return out


def load(force=False):
    if OUT.exists() and not force:
        return json.loads(OUT.read_text())
    out = build()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    tmp = OUT.with_suffix(".tmp.json")
    tmp.write_text(json.dumps(out))
    tmp.replace(OUT)
    return out


def preview(st, path, equal=False):
    from PIL import Image, ImageDraw
    s = 0.25
    W, H = int(st["W"] * s) + 40, int(st["H"] * s) + 40
    im = Image.new("RGB", (W, H), (40, 30, 24))
    d = ImageDraw.Draw(im)
    for l in st["logs"]:
        x, y, r = (l["xe"], l["ye"], st["r_eq"]) if equal else (l["x"], l["y"], l["r"])
        x, y, r = 20 + x * s, 20 + y * s, r * s
        col = (240, 150, 60) if l["name"] else (200, 186, 160)
        d.ellipse([x - r, y - r, x + r, y + r], fill=col, outline=(60, 40, 30))
        if l["name"]:
            d.text((x - 20, y - 5), l["name"][:8], fill=(0, 0, 0))
    im.save(path)


if __name__ == "__main__":
    st = load(force="--force" in sys.argv)
    print(f"pile {st['W']:.0f} x {st['H']:.0f}, K {st['K']:.1f} px^2 per %, r_eq {st['r_eq']:.1f}, cord rows {st['rows_eq']}, "
          f"density {st['area_all'] / (st['W'] * st['H']):.3f}")
    for l in st["logs"][:10]:
        print(f"  {l['name']:<20} {l['w']:.3f}%  r {l['r']:.0f}  at ({l['x']:.0f}, {l['y']:.0f})")
    rs = sorted(l["r"] for l in st["logs"])
    print(f"  smallest r {rs[0]:.1f}, median r {rs[250]:.1f}, no. 11 r {st['logs'][10]['r']:.0f}")
    print(f"  bundle of {len(st['bundle'])}: R {st['bundle_R']:.0f} (Apple r {st['logs'][1]['r']:.0f})")
    if "--png" in sys.argv:
        p = sys.argv[sys.argv.index("--png") + 1]
        preview(st, p)
        preview(st, p.replace(".png", "_eq.png"), equal=True)
