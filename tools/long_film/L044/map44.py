"""Stage 3: build films/L044_nirma/maps44.json (coastline outlines for IV's Gujarat insets and V's route map) from Natural
Earth's 1:50m LAND polygons (public domain; via the world-atlas@2 TopoJSON package, ISC: land-50m.json, downloaded once to
scratchpad/L044/s3/mapdata/). LAND ONLY: no country or state borders at all (so no border in dispute is drawn).
  python3 map44.py [land-50m.json]
The route map drops islands under 1.5 degrees across. Each map: equirectangular (x = (lon - lon0) * cos(lat0), y = -(lat - lat0), in degrees), rings simplified (Douglas-Peucker),
kept if they touch the window. Places are APPROXIMATE (the film labels them so): the Trona point is the Commons photo's GPS."""
import json, math, pathlib, sys
SRC = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "/tmp/claude-0/s/304593061043/scratchpad/L044/s3/mapdata/land-50m.json")
OUT = pathlib.Path("/home/user/money-channel/films/L044_nirma/maps44.json")
topo = json.loads(SRC.read_text())
sc, tr = topo["transform"]["scale"], topo["transform"]["translate"]
arcs = []
for a in topo["arcs"]:
    x = y = 0; pts = []
    for dx, dy in a:
        x += dx; y += dy
        pts.append((x * sc[0] + tr[0], y * sc[1] + tr[1]))
    arcs.append(pts)


def ring(idx):
    out = []
    for i in idx:
        p = arcs[i] if i >= 0 else arcs[~i][::-1]
        out.extend(p if not out else p[1:])
    return out


rings = []
for g in topo["objects"]["land"]["geometries"]:
    polys = g["arcs"] if g["type"] == "MultiPolygon" else [g["arcs"]]
    for poly in polys:
        for r in poly:
            rings.append(ring(r))


def dp(pts, eps):
    if len(pts) < 3:
        return pts
    (x0, y0), (x1, y1) = pts[0], pts[-1]
    dx, dy = x1 - x0, y1 - y0; L = math.hypot(dx, dy) or 1e-12
    dmax, k = -1, 0
    for i in range(1, len(pts) - 1):
        d = abs(dy * (pts[i][0] - x0) - dx * (pts[i][1] - y0)) / L
        if d > dmax:
            dmax, k = d, i
    if dmax > eps:
        return dp(pts[:k + 1], eps)[:-1] + dp(pts[k:], eps)
    return [pts[0], pts[-1]]


def dpr(pts, eps):
    """Douglas-Peucker for a closed ring: split at the point farthest from the first"""
    if len(pts) < 4:
        return pts
    x0, y0 = pts[0]
    k = max(range(len(pts)), key=lambda i: (pts[i][0] - x0) ** 2 + (pts[i][1] - y0) ** 2)
    return dp(pts[:k + 1], eps)[:-1] + dp(pts[k:], eps)


def clip(poly, l0, b0, l1, b1):
    """Sutherland-Hodgman: a polygon clipped to the rectangle"""
    def cut(P, inside, inter):
        out = []
        for i in range(len(P)):
            a, b = P[i - 1], P[i]
            if inside(b):
                if not inside(a):
                    out.append(inter(a, b))
                out.append(b)
            elif inside(a):
                out.append(inter(a, b))
        return out
    def ix(x):
        return lambda a, b: (x, a[1] + (b[1] - a[1]) * (x - a[0]) / ((b[0] - a[0]) or 1e-12))
    def iy(y):
        return lambda a, b: (a[0] + (b[0] - a[0]) * (y - a[1]) / ((b[1] - a[1]) or 1e-12), y)
    P = poly
    for inside, inter in ((lambda p: p[0] >= l0, ix(l0)), (lambda p: p[0] <= l1, ix(l1)),
                          (lambda p: p[1] >= b0, iy(b0)), (lambda p: p[1] <= b1, iy(b1))):
        if not P:
            break
        P = cut(P, inside, inter)
    return P


def build(win, lat0, lon0, eps, wrap=False, minlen=4, minsize=0.0):
    l0, b0, l1, b1 = win
    c = math.cos(math.radians(lat0))
    out = []
    m = 0.5
    for r in rings:
        rr = [((lo + 360 if (wrap and lo < -30) else lo), la) for lo, la in r]
        los = [p[0] for p in rr]; las = [p[1] for p in rr]
        if max(los) < l0 or min(los) > l1 or max(las) < b0 or min(las) > b1:
            continue
        if max(max(los) - min(los), max(las) - min(las)) < minsize:     # tiny islands dropped (generic outline)
            continue
        cl = clip(rr, l0 - m, b0 - m, l1 + m, b1 + m)
        if len(cl) < 3:
            continue
        s = dpr(cl, eps)
        if len(s) < minlen:
            continue
        out.append([[round((lo - lon0) * c, 4), round(-(la - lat0), 4)] for lo, la in s])
    def P(lat, lon):
        lon = lon + 360 if (wrap and lon < -30) else lon
        return [round((lon - lon0) * c, 4), round(-(lat - lat0), 4)]
    box = [(l0 - lon0) * c, -(b1 - lat0), (l1 - lon0) * c, -(b0 - lat0)]
    return dict(rings=out, box=[round(v, 4) for v in box], lat0=lat0, lon0=lon0, P=P)


maps = {}
g = build((68.0, 20.3, 74.6, 24.7), 22.5, 71.3, 0.012)
PLACES_G = {"ALINDRA": (22.55, 73.20), "KALATALAV": (21.90, 71.98), "PORBANDAR": (21.64, 69.61), "GUJARAT": (24.05, 71.0),
            "ARABIAN SEA": (20.9, 69.2)}
maps["gujarat"] = dict(rings=g["rings"], box=g["box"], places={k: g["P"](*v) for k, v in PLACES_G.items()})
g2 = build((68.6, 20.5, 73.9, 23.6), 22.05, 71.25, 0.010)                  # IV's 4F recap: a closer window on the three plants
maps["gujarat2"] = dict(rings=g2["rings"], box=g2["box"], places={k: g2["P"](*v) for k, v in PLACES_G.items()})
w = build((50.0, 12.0, 262.0, 50.0), 31.0, 156.0, 0.10, wrap=True, minsize=1.5)
PLACES_W = {"GUJARAT": (22.4, 71.5), "TRONA": (35.76, -117.38), "CALIFORNIA": (37.0, -119.5), "INDIA": (23.0, 79.0),
            "PACIFIC OCEAN": (28.0, 180.0)}
maps["route"] = dict(rings=w["rings"], box=w["box"], places={k: w["P"](*v) for k, v in PLACES_W.items()})
maps["_source"] = ("Natural Earth 1:50m land polygons (public domain), via world-atlas@2 land-50m.json (ISC); land only, no "
                   "borders; equirectangular; places approximate (Trona: the Commons photo's GPS)")
OUT.write_text(json.dumps(maps, separators=(",", ":")))
print(OUT, OUT.stat().st_size, "bytes;", {k: len(v["rings"]) for k, v in maps.items() if k != "_source"},
      {k: sum(len(r) for r in v["rings"]) for k, v in maps.items() if k != "_source"})
print({k: v["box"] for k, v in maps.items() if k != "_source"})
