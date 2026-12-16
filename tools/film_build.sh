#!/usr/bin/env bash
# Build steps for a cinematic-film project (films/<name>), with our Kokoro voice.
#   tools/film_build.sh films/NAME voice          beats lint -> Kokoro takes -> split -> narration/timing -> fonts, map, assets
#   tools/film_build.sh films/NAME probe 2,5,9    stills at those seconds (1280x720, or 540x960 for vertical) -> out/probe/
#   tools/film_build.sh films/NAME final          cues -> sfx -> mix -> full render -> captions -> out/final_captions.mp4
# Size comes from films/NAME/meta.json "format": "short" (1080x1920) or "long" (1920x1080).
set -euo pipefail
cd "$(dirname "$0")/.."
P="$1"; STEP="$2"; S=.claude/skills/cinematic-film/scripts
FMT=$(python3 -c "import json,sys;print(json.load(open('$P/meta.json')).get('format','short'))")
SPEED=$(python3 -c "import json,sys;print(json.load(open('$P/meta.json')).get('speed',1.0))")
VOICE=$(python3 -c "import json;print(json.load(open('$P/meta.json')).get('voice') or json.load(open('films/_kit/voice.json'))['voice'])")
if [ "$FMT" = short ]; then SIZE=1080x1920; DRAFT=540x960; else SIZE=1920x1080; DRAFT=1280x720; fi
q() { grep -v "Fontconfig" || true; }
case "$STEP" in
  voice)
    python3 $S/make_beats.py --project "$P" 2>&1 | q
    ENGINE=$(python3 -c "import json;print(json.load(open('$P/meta.json')).get('engine') or json.load(open('films/_kit/voice.json')).get('engine','kokoro'))")
    if [ "$ENGINE" = chatterbox ] && [ "${KEEP_TAKES:-0}" != 1 ]; then
      /home/user/tts-venv/bin/python tools/chatterbox_film.py "$P" > "$P/audio/chatterbox.log" 2>&1 || { tail -20 "$P/audio/chatterbox.log"; echo "chatterbox voice FAILED"; exit 1; }
      grep -v -i "warn\|deprecat\|Sampling" "$P/audio/chatterbox.log" | tail -20
    elif [ "$ENGINE" != chatterbox ]; then
      python3 $S/tts_say.py --project "$P" --cmd "python3 $PWD/tools/kokoro_take.py {txt} {out} $VOICE $SPEED 650" 2>&1 | q
    fi
    python3 $S/split_takes.py --project "$P" 2>&1 | q | tail -4
    # Shorts: start at once, loop quickly. meta.json may set "lead" / "tail" (seconds) for a film.
    NARR=$(python3 -c "import json;m=json.load(open('$P/meta.json'));s=m.get('format','short')=='short';l=m.get('lead',0.3 if s else None);t=m.get('tail',1.2 if s else None);print(('--lead %s '%l if l is not None else '')+('--tail %s'%t if t is not None else ''))")
    python3 $S/build_narration.py --project "$P" $NARR 2>&1 | q | tail -2
    python3 $S/get_fonts.py --project "$P" 2>&1 | q
    [ -f "$P/map.json" ] && python3 $S/make_map.py --project "$P" 2>&1 | q
    python3 $S/prep_assets.py --project "$P" 2>&1 | q
    python3 $S/make_beats.py --project "$P" 2>&1 | q | tail -3 ;;
  probe)
    python3 $S/render.py --project "$P" --probe "$3" --size $DRAFT 2>&1 | q | tail -2 ;;
  strip)
    python3 $S/render.py --project "$P" --strip "$3" --size $DRAFT 2>&1 | q | tail -2 ;;
  final)
    python3 $S/render.py --project "$P" --cues 2>&1 | q | tail -1
    python3 $S/build_sfx.py --project "$P" 2>&1 | q | tail -1
    python3 $S/mix_soundtrack.py --project "$P" 2>&1 | q | tail -1
    python3 $S/render.py --project "$P" --size $SIZE --out out/final.mp4 --audio audio/mix.m4a 2>&1 | q | tail -1
    if [ "$FMT" = short ]; then python3 tools/film_captions_short.py "$P" 2>&1 | q | tail -1   # phone-sized, at 79% height
    else python3 $S/burn_captions.py --project "$P" --video out/final.mp4 --audio audio/mix.m4a --style highlighter --out out/final_captions.mp4 2>&1 | q | tail -1; fi
    python3 $S/burn_captions.py --project "$P" --srt-only --out out/captions.srt 2>&1 | q | tail -1
    python3 $S/fetch_commons.py credits --project "$P" 2>&1 | q | tail -1 ;;
  *) echo "unknown step $STEP"; exit 2 ;;
esac
