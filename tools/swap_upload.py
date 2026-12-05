"""Replace already-scheduled (not yet public) videos with re-rendered versions, keeping the same publish time.

Order per id: upload the new file (same publish time) -> only if that worked, delete the old scheduled copy
via the API -> mark the old posted.json entry superseded. If the upload fails (e.g. YouTube's daily upload limit),
the old copy stays untouched, so a slot is never empty and nothing is ever published twice.
Only touches copies whose publish time is at least 3 hours away.

  python3 tools/swap_upload.py ID [ID ...]      # stops cleanly at the daily upload limit; re-run later
"""
import datetime as dt, json, os, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "pipeline"))
POSTED = os.path.join(ROOT, "pipeline", "posted.json")
# renders older than this predate the hook v2 opening (render.py commit 2026-12-05 21:32 UTC)
HOOK_V2_SINCE = dt.datetime(2026, 12, 5, 21, 32, tzinfo=dt.timezone.utc)


def active(posted, i):
    es = [e for e in posted if e["id"] == i and e.get("publish_at") and not e.get("superseded") and not e.get("test")]
    return es[-1] if es else None


def main(ids):
    from upload import youtube_client
    yt = youtube_client()
    now = dt.datetime.now(dt.timezone.utc)
    for i in ids:
        posted = json.load(open(POSTED))
        old = active(posted, i)
        if not old:
            print(f"SKIP {i}: nothing scheduled"); continue
        when = dt.datetime.fromisoformat(old["publish_at"].replace("Z", "+00:00"))
        if when < now + dt.timedelta(hours=3):
            print(f"SKIP {i}: publishes at {when:%d %b %H:%M}Z, too close to swap"); continue
        if old.get("swapped_version") == "hook_v2":
            print(f"SKIP {i}: already the new version"); continue
        video = os.path.join(ROOT, "output", i + ".mp4")
        uploaded = dt.datetime.fromisoformat(old["uploaded_at"].replace("Z", "+00:00"))
        if not os.path.exists(video) or dt.datetime.fromtimestamp(os.path.getmtime(video), dt.timezone.utc) < max(uploaded, HOOK_V2_SINCE):
            print(f"SKIP {i}: no hook-v2 render in output/ (render it first)"); continue
        cmd = [sys.executable, os.path.join(ROOT, "pipeline", "upload.py"), os.path.join(ROOT, "pipeline", "specs", i + ".json"),
               video, "--publish-at", when.isoformat(), "--allow-repeat"]
        thumb = os.path.join(ROOT, "output", i + "_thumb.png")
        if os.path.exists(thumb):
            cmd += ["--thumb", thumb]
        chap = os.path.join(ROOT, "output", i + "_chapters.txt")
        if i.startswith("L") and os.path.exists(chap):
            cmd += ["--chapters", chap]
        print(f"=== {i} -> {when.isoformat()}", flush=True)
        out = subprocess.run(cmd, capture_output=True, text=True)
        text = out.stdout + out.stderr
        if "uploadLimitExceeded" in text:
            print("STOPPED: YouTube daily upload limit; old copies untouched. Run again later."); return 0
        posted = json.load(open(POSTED))
        new = [e for e in posted if e["id"] == i and e.get("video_id") != old["video_id"] and not e.get("superseded")
               and e.get("uploaded_at", "") > old["uploaded_at"]]
        if out.returncode != 0 or not new:
            print(f"FAILED {i}: new upload did not complete; old copy kept.\n{text[-600:]}"); return 1
        try:
            yt.videos().delete(id=old["video_id"]).execute()
        except Exception as e:  # noqa: BLE001
            print(f"WARNING {i}: new copy {new[-1]['video_id']} uploaded but deleting old {old['video_id']} failed: {e}\n"
                  f"Two copies are scheduled for {when:%d %b %H:%M}Z: delete {old['video_id']} before then.")
            return 1
        for e in posted:
            if e.get("video_id") == old["video_id"]:
                e.update(superseded=True, deleted=True, superseded_reason="replaced by hook v2 re-render")
            if e.get("video_id") == new[-1]["video_id"]:
                e["swapped_version"] = "hook_v2"
        json.dump(posted, open(POSTED, "w"), indent=2, ensure_ascii=False)
        open(POSTED, "a").write("\n")
        print(f"SWAPPED {i}: {old['video_id']} -> {new[-1]['video_id']}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
