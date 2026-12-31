"""Measure the final description as pipeline/upload.py builds it (L032's measure_desc method):
python3 measure_desc39s4.py SPEC_JSON CHAPTERS_TXT PUBLISH_AT  -> prints bytes of the description and of each localized one."""
import json, sys
sys.path.insert(0, "/home/user/money-channel/pipeline")
sys.path.insert(0, "/home/user/money-channel")
import importlib.util
spec_u = importlib.util.spec_from_file_location("upload", "/home/user/money-channel/pipeline/upload.py")
U = importlib.util.module_from_spec(spec_u); spec_u.loader.exec_module(U)
spec = json.load(open(sys.argv[1]))
ch = open(sys.argv[2]).read()
body = U.build_body(spec, chapters=ch, privacy="private", publish_at=sys.argv[3])
d = body["snippet"]["description"]
print("description bytes:", len(d.encode("utf-8")), "max", U.MAX_DESC)
for k, v in (body.get("localizations") or {}).items():
    print(" ", k, len(v["description"].encode("utf-8")), v["title"])
open("/tmp/claude-0/s/304593061043/scratchpad/L039/s4/description_final.txt", "w").write(d)
