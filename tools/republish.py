"""Re-publish re-edited versions of videos that are already PUBLIC (owner request, 5 Dec 2026).

The new copy is uploaded as public right away. The old public copy is NOT deleted: the owner switches it to
private in Studio. Its posted.json entry is marked superseded + needs_private so checks don't count it.

  python3 tools/republish.py ID [ID ...]   # stops cleanly at YouTube's daily upload limit; re-run later
  python3 tools/republish.py --list        # old copies the owner still has to switch to private
"""
import datetime as dt, json, os, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "pipeline"))
POSTED = os.path.join(ROOT, "pipeline", "posted.json")
# renders older than this predate the hook v2 opening (render.py commit 2026-12-05 21:32 UTC)
HOOK_V2_SINCE = dt.datetime(2026, 12, 5, 21, 32, tzinfo=dt.timezone.utc)


def show_list():
    from upload import youtube_client
    posted = json.load(open(POSTED))
    olds = [e for e in posted if e.get("needs_private")]
    if not olds:
        return
    yt = youtube_client()
    st = {}
    ids = [e["video_id"] for e in olds]
    for k in range(0, len(ids), 50):
        for v in yt.videos().list(part="status", id=",".join(ids[k:k + 50])).execute().get("items", []):
            st[v["id"]] = v["status"]["privacyStatus"]
    changed = False
    for e in olds:
        if st.get(e["video_id"], "gone") != "public":       # owner already made it private (or deleted it)
            e.pop("needs_private"); e["made_private"] = True; changed = True
            continue
        print(f"MAKE PRIVATE: {e['title']}  https://studio.youtube.com/video/{e['video_id']}/edit  "
              f"(new copy: https://youtu.be/{e.get('replaced_by', '?')})")
    if changed:
        json.dump(posted, open(POSTED, "w"), indent=2, ensure_ascii=False); open(POSTED, "a").write("\n")


def main(ids):
    for i in ids:
        posted = json.load(open(POSTED))
        olds = [e for e in posted if e["id"] == i and e.get("publish_at") and not e.get("superseded") and not e.get("test")]
        if not olds:
            print(f"SKIP {i}: no active copy"); continue
        old = olds[-1]
        if old.get("swapped_version") == "hook_v2":
            print(f"SKIP {i}: already republished"); continue
        if dt.datetime.fromisoformat(old["publish_at"].replace("Z", "+00:00")) > dt.datetime.now(dt.timezone.utc):
            print(f"SKIP {i}: not public yet (use swap_upload.py)"); continue
        video = os.path.join(ROOT, "output", i + ".mp4")
        uploaded = dt.datetime.fromisoformat(old["uploaded_at"].replace("Z", "+00:00"))
        if not os.path.exists(video) or dt.datetime.fromtimestamp(os.path.getmtime(video), dt.timezone.utc) < max(uploaded, HOOK_V2_SINCE):
            print(f"SKIP {i}: no hook-v2 render in output/ (render it first)"); continue
        cmd = [sys.executable, os.path.join(ROOT, "pipeline", "upload.py"), os.path.join(ROOT, "pipeline", "specs", i + ".json"),
               video, "--privacy", "public", "--allow-repeat"]
        thumb = os.path.join(ROOT, "output", i + "_thumb.png")
        if os.path.exists(thumb):
            cmd += ["--thumb", thumb]
        chap = os.path.join(ROOT, "output", i + "_chapters.txt")
        if i.startswith("L") and os.path.exists(chap):
            cmd += ["--chapters", chap]
        print(f"=== {i} (public now)", flush=True)
        out = subprocess.run(cmd, capture_output=True, text=True)
        text = out.stdout + out.stderr
        if "uploadLimitExceeded" in text:
            print("STOPPED: YouTube daily upload limit; run again later."); return 0
        posted = json.load(open(POSTED))
        new = [e for e in posted if e["id"] == i and e.get("video_id") != old["video_id"] and not e.get("superseded")
               and e.get("uploaded_at", "") > old["uploaded_at"]]
        if out.returncode != 0 or not new:
            print(f"FAILED {i}:\n{text[-600:]}"); return 1
        now = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z")
        for e in posted:
            if e.get("video_id") == old["video_id"]:
                e.update(superseded=True, needs_private=True, replaced_by=new[-1]["video_id"],
                         superseded_reason="re-edited copy published; owner switches this one to private")
            if e.get("video_id") == new[-1]["video_id"]:
                e["swapped_version"] = "hook_v2"
                e["publish_at"] = e.get("publish_at") or now
        json.dump(posted, open(POSTED, "w"), indent=2, ensure_ascii=False); open(POSTED, "a").write("\n")
        print(f"REPUBLISHED {i}: new https://youtu.be/{new[-1]['video_id']} (old {old['video_id']} -> owner makes private)", flush=True)
    return 0


if __name__ == "__main__":
    if sys.argv[1:] == ["--list"]:
        show_list()
    else:
        sys.exit(main(sys.argv[1:]))
