"""Measure the description as pipeline/upload.py build_body builds it (run from pipeline/)."""
import json, os, sys
sys.path.insert(0, os.getcwd())
import upload
spec = json.load(open("specs/L043_sip_explained.json"))
ch = open("../output/L043_sip_explained_chapters.txt").read()
body = upload.build_body(spec, chapters=ch, privacy="private", publish_at="2027-02-12T18:00:00Z")
d = body["snippet"]["description"] if isinstance(body, dict) and "snippet" in body else body
if not isinstance(d, str):
    d = json.dumps(d)
open("/tmp/claude-0/s/304593061043/scratchpad/L043/s4/description_final.txt", "w").write(d)
print(len(d.encode("utf-8")), "bytes")
for lang, loc in (body.get("localizations", {}) or {}).items():
    print(lang, len(loc.get("description", "").encode("utf-8")))
