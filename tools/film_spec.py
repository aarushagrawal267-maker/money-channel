"""Turn a finished cinematic-film project into what the upload pipeline expects.

  python3 tools/film_spec.py films/<id>     -> pipeline/specs/<id>.json, output/<id>.mp4, output/<id>_thumb.png

The spec's `scenes` hold the spoken lines (for tools/voice_check.py) and one `photo` entry per real photo, so
pipeline/upload.py adds the photo credits to the description exactly as it does for the older videos."""
import json, os, shutil, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
proj = os.path.abspath(sys.argv[1])
meta = json.load(open(os.path.join(proj, "meta.json")))
script = json.load(open(os.path.join(proj, "script.json")))
photos = json.load(open(os.path.join(proj, "photos.json"))) if os.path.exists(os.path.join(proj, "photos.json")) else {"photos": []}
assert os.path.basename(proj) == meta["id"], "folder name must equal meta id"
assert len(meta["title"]) <= 60, len(meta["title"])
scenes = [{"say": l["spoken"], "visual": {"type": "film"}} for t in script["takes"] for l in t["lines"]]
for p in photos["photos"]:
    assert p.get("license_ok") and p.get("asset"), f"photo {p['id']} must come from assets/photos via tools/film_photo.py"
    scenes.append({"say": "", "visual": {"type": "photo", "file": f"assets/photos/{p['asset']}.jpg"}})
desc = meta["description"].rstrip()
recs = photos.get("recreations") or []
if recs and "recreat" not in desc.lower():
    head, sep, tags = desc.rpartition("\n\n")          # keep the hashtag line last
    desc = f"{head}\n\nDocuments shown are recreations drawn for this video; quoted words are from the originals.{sep}{tags}"
spec = {"id": meta["id"], "film": True, "format": meta.get("format", "short"), "title": meta["title"], "description": desc,
        "tags": meta.get("tags", []), "localizations": meta.get("localizations", {}), "thumbnail": meta.get("thumbnail", {}),
        "currency": meta.get("currency", "usd"), "scenes": scenes}
out = os.path.join(ROOT, "pipeline", "specs", meta["id"] + ".json")
json.dump(spec, open(out, "w"), ensure_ascii=False, indent=1)
os.makedirs(os.path.join(ROOT, "output"), exist_ok=True)
video = os.path.join(proj, "out", "final_captions.mp4")
if os.path.exists(video):
    dst = os.path.join(ROOT, "output", meta["id"] + ".mp4")
    if os.path.getsize(video) > 400e6:      # film grain makes long renders ~1 GB: re-encode for a reliable upload
        import subprocess
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", video, "-c:v", "libx264", "-crf", "21", "-preset", "medium",
                        "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", dst], check=True)
    else:
        shutil.copy(video, dst)
    sys.path.insert(0, os.path.join(ROOT, "pipeline"))
    if spec["thumbnail"]:
        if spec["format"] == "long":
            import render_long; render_long.make_thumb(spec, os.path.join(ROOT, "output"))
        else:
            import render; render.make_short_thumb(spec, os.path.join(ROOT, "output"))
# YouTube chapters for long films: meta.json "chapters": [{"title": ..., "line": <first line id>}] + audio/timing.json
tj = os.path.join(proj, "audio", "timing.json")
if meta.get("chapters") and os.path.exists(tj):
    timing = json.load(open(tj))
    segs = timing["segments"] if isinstance(timing, dict) else timing
    start = {}
    for s in segs:
        lid = s.get("id", s.get("line"))
        t0 = s.get("start", s.get("t0"))
        if lid is not None and t0 is not None:
            start[int(lid)] = float(t0)
    rows = []
    for i, c in enumerate(meta["chapters"]):
        t = 0 if i == 0 else int(start[int(c["line"])])
        rows.append(f"{t // 60}:{t % 60:02d} {c['title']}")
    open(os.path.join(ROOT, "output", meta["id"] + "_chapters.txt"), "w").write("\n".join(rows) + "\n")
print(out, "video" if os.path.exists(video) else "NO VIDEO YET")
