#!/usr/bin/env bash
# Upload every video in pipeline/schedule.txt that isn't on the channel yet, in schedule order, with its
# publish time. Renders first if the .mp4 is missing (a fresh container has no output/).
# Never uploads twice: skips ids scheduled in pipeline/posted.json AND titles already on the channel.
# Stops cleanly at YouTube's daily upload limit (run again later) and on quota/auth errors.
# Exit code: 0 = all done or cleanly stopped at the daily limit; 1 = something failed (see output).
set -uo pipefail
cd "$(dirname "$0")/.."
[ -s models/kokoro-v1.0.onnx ] || ./setup.sh </dev/null || exit 1

# Re-edited replacements: mark old copies the owner has deleted as superseded so their new versions upload.
python3 tools/replacements.py </dev/null || echo "(could not check replacements)"

# Re-rendered versions of scheduled videos (pipeline/swap.txt): upload new copy first, then delete the old one.
if [ -s pipeline/swap.txt ]; then
  swap_out=$(python3 tools/swap_upload.py $(grep -v '^#' pipeline/swap.txt) </dev/null 2>&1); echo "$swap_out" | grep -E "SWAPPED|FAILED|WARNING|STOPPED"
  if grep -q "STOPPED: YouTube daily upload limit" <<<"$swap_out"; then echo "STOPPED: YouTube daily upload limit (during swaps); run again later."; exit 0; fi
fi

# Re-edited copies of public videos (pipeline/republish.txt): publish the new copy; the owner makes the old one private.
if [ -s pipeline/republish.txt ]; then
  rep_out=$(python3 tools/republish.py $(grep -v '^#' pipeline/republish.txt) </dev/null 2>&1); echo "$rep_out" | grep -E "REPUBLISHED|FAILED|STOPPED"
  if grep -q "STOPPED: YouTube daily upload limit" <<<"$rep_out"; then echo "STOPPED: YouTube daily upload limit (during re-publishing); run again later."; exit 0; fi
fi

# Titles already on the channel (scheduled, public or private, except retired copies).
ON_CHANNEL=$(python3 tools/channel_titles.py </dev/null) || { echo "Could not read the channel's videos; stopping to avoid duplicates."; exit 1; }
failures=0

# Read the schedule on fd 3 so nothing inside the loop (ffmpeg, python) can swallow schedule lines.
while read -r id when <&3; do
  [ -z "${id:-}" ] && continue
  [[ "$id" == \#* ]] && continue
  if [ -f pipeline/hold.txt ] && grep -qx -- "$id" pipeline/hold.txt; then echo "HOLD $id (being re-edited; see pipeline/hold.txt)"; continue; fi
  done_already=$(python3 - "$id" </dev/null <<'PY'
import json, sys
print(any(e["id"] == sys.argv[1] and e.get("publish_at") and not e.get("superseded")
          for e in json.load(open("pipeline/posted.json"))))
PY
)
  [ "$done_already" = "True" ] && continue
  if [ -d "films/$id" ]; then                      # cinematic film: the upload spec comes from films/<id>/meta.json
    if ! python3 tools/film_spec.py "films/$id" >/dev/null </dev/null; then
      echo "FAILED $id: film meta checks failed; not uploading it"; failures=$((failures + 1)); continue
    fi
  elif ! (cd pipeline/specs && python3 "$id.py" >/dev/null </dev/null); then
    echo "FAILED $id: spec checks failed; not uploading it"; failures=$((failures + 1)); continue
  fi
  title=$(python3 -c "import json,sys;print(json.load(open(sys.argv[1]))['title'])" "pipeline/specs/$id.json" </dev/null)
  if grep -Fxq -- "$title" <<<"$ON_CHANNEL"; then echo "SKIP $id: already on the channel"; continue; fi
  if [ "$(python3 -c "import datetime as d,sys;print(d.datetime.fromisoformat(sys.argv[1])<=d.datetime.now(d.timezone.utc)+d.timedelta(minutes=20))" "$when" </dev/null)" = "True" ]; then
    echo "MISSED SLOT $id $when (not uploaded; give it a new time in schedule.txt)"; failures=$((failures + 1)); continue
  fi
  if [ ! -s "output/$id.mp4" ]; then
    tools/render_batch.sh "$id" </dev/null
    if [ ! -s "output/$id.mp4" ]; then echo "FAILED $id: render failed"; failures=$((failures + 1)); continue; fi
  fi
  extra=()
  [[ $id == L* ]] && extra=(--chapters "output/${id}_chapters.txt")
  [ -s "output/${id}_thumb.png" ] && extra+=(--thumb "output/${id}_thumb.png")
  echo "=== $id $when"
  out=$(python3 pipeline/upload.py "pipeline/specs/$id.json" "output/$id.mp4" --publish-at "$when" "${extra[@]}" 2>&1 </dev/null)
  rc=$?
  echo "$out" | grep -vE "uploaded [0-9]+%" | tail -3
  if grep -q uploadLimitExceeded <<<"$out"; then echo "STOPPED: YouTube daily upload limit; run again later."; break; fi
  if grep -qE "quotaExceeded|invalid_grant|unauthorized|insufficientPermissions|HttpError 40[13]" <<<"$out"; then
    echo "STOPPED: YouTube API quota or login problem; see the error above."; failures=$((failures + 1)); break
  fi
  if [ $rc -ne 0 ]; then echo "FAILED $id: upload error"; failures=$((failures + 1)); fi
done 3< <(grep -v '^#' pipeline/schedule.txt)

# Put new uploads into their topic playlists (needs the manage permission; skipped quietly without it).
python3 tools/seo_live.py playlists </dev/null 2>&1 | grep -E "created|done|NO_EDIT" | tail -3

[ "$failures" -eq 0 ] ||{ echo "$failures problem(s); see above."; exit 1; }
