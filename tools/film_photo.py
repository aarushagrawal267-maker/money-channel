"""Add a credited photo from assets/photos/ to a cinematic-film project (films/<project>/photos.json).

  python3 tools/film_photo.py films/NAME P01 spanx_store "Spanx store front" [--kind photo|doc] [--crop 0.1,0,0.9,1]

Find new photos first with tools/fetch_photo.py (Openverse; CC BY / CC0 / PD only). The Commons API that the
skill's own fetch_commons.py uses answers 429 from this cloud machine, so photos go through this route."""
import argparse, json, os, re, shutil
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ap = argparse.ArgumentParser()
ap.add_argument("project"); ap.add_argument("id"); ap.add_argument("asset"); ap.add_argument("what")
ap.add_argument("--kind", default="photo"); ap.add_argument("--crop", default=None)
a = ap.parse_args()
src = os.path.join(ROOT, "assets", "photos", a.asset + ".jpg")
cred = json.load(open(os.path.join(ROOT, "assets", "photos", a.asset + ".json")))
assert re.search(r"CC BY(?!-N)|CC0|Public|PDM|PD", cred["license"], re.I), cred["license"]
pj = os.path.join(a.project, "photos.json")
spec = json.load(open(pj)) if os.path.exists(pj) else {"grade": "natural", "photos": [], "recreations": []}
os.makedirs(os.path.join(a.project, "assets", "photos"), exist_ok=True)
fn = f"{a.id}_{a.asset}.jpg"
shutil.copy(src, os.path.join(a.project, "assets", "photos", fn))
e = {"id": a.id, "what": a.what, "kind": a.kind, "file": fn, "asset": a.asset, "credit": cred["creator"],
     "license": cred["license"], "license_url": cred.get("license_url", ""), "source": cred.get("source_url", ""),
     "license_ok": True}
if a.crop:
    e["crop"] = [float(x) for x in a.crop.split(",")]
spec["photos"] = [p for p in spec["photos"] if p["id"] != a.id] + [e]
spec["photos"].sort(key=lambda p: p["id"])
json.dump(spec, open(pj, "w"), indent=1, ensure_ascii=False)
print(f"{a.id}: {fn}  [{cred['license']}]  {cred['creator']}")
