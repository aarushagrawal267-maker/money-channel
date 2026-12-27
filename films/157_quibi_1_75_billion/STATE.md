# 157_quibi_1_75_billion: FINISHED (27 Dec 2026)

NEW topic (pillar case_study, currency USD). Airs Tue 12 Jan 2027 22:30 IST (Tue 12 Jan, 12:00 pm ET).
Brief: /tmp/claude-0/s/304593061043/scratchpad/brief157.txt. Scratch: /tmp/claude-0/s/304593061043/scratchpad/157/.
STATUS: FINISHED. Not uploaded, not scheduled, not committed (audio/takes, audio/*.json, fonts/ not in git yet). No related long film (grep quibi films/*/meta.json: none).
Title: "Why Did Quibi Fail? $1.75 Billion, Shut Down in 6 Months" (working title said "$1.75 Billion Gone in 6
Months": changed, the money was not all gone in six months: ~$350M was reportedly left to return, and it was raised
2018-2020).

## Research (27 Dec 2026): see facts.py docstring (11 sources) and script.json fact_notes
- $1.75B in two rounds ($1B 2018 + $750M Mar 2020): Crunchbase News Oct 21 2020 CONFIRMED (+TechCrunch Mar 4 2020, AP).
- Shutdown announced Wed Oct 21 2020, ~6 months after the Apr 6 2020 launch: NBC News, AP, CNBC CONFIRMED.
- Lead "Business Insider via Yahoo: ~500,000 subscribers, ~$350M left (The Information)": the page has NEITHER.
  CHANGED: ~450,000 subscribers at the announcement (WSJ via Next TV, Nov 3 2020; Deadline: "500,000 or so sign-ups"),
  said "under half a million", REPORTED. $350M left to return: NBC News, TechCrunch (The Information), WSJ via Next TV.
- Last day Dec 1 2020 (Deadline + Quibi statement). Founders' letter quote (Fortune). YouTube Shorts 200B+ daily views
  (YouTube blog Jun 18 2025); TikTok 1B+ monthly (TikTok newsroom Sep 27 2021). Goal 7.4M (WSJ via Next TV).

## Look: THE DARK STAGE
A Hollywood soundstage floor at night from above: charcoal-painted concrete with joints and dolly scuffs, warm
work-light pools, white floor-paint words (Big Shoulders Display) with safety-yellow figures, coloured spike-tape strips
(Space Mono), black label-maker tape (Space Grotesk), a chalked clapperboard (Caveat), cables, sandbags, apple boxes,
and a GHOST LIGHT. On 'dark' the work lights cut out: only the ghost light stays on; then a phone on the floor wakes with
a free vertical feed whose last card is this film's own first frame (YOU ARE HERE). TRUE SCALE: 1,750 film cans, one per
$1 million (1,000 for 2018 + 750 for 2020); 350 light up for the reported $350M left. Subscribers: tape bars on one scale
(7.4M goal vs ~450,000 = 6.1%).

## Progress
- [x] research, facts.py, script.json (scratch 157/tools/make_script.py), beats 0 warnings
- [x] fonts (fonts/LICENSES.txt), make_board.py (floor, crepe, can)
- [x] voice v1 (Chatterbox, "Quibi" spoken as "Quibby": medium.en hears "Quibi"); v1 takes in scratch 157/takes_v1.
      Line 4 re-worded ("shows of ten" heard "shows if 10") -> re-voice --only T02_pitch
- [x] voice v2 (only T02 re-voiced, KEEP_TAKES=1 voice): 41.80 s. small.en: 1.00 x11, line 1 0.50 (spelling
      "Quibby" vs heard "Quibi": correct), 9 0.92 ("1st"), 13 0.86 ("by demand"); medium.en beam 5
      (audio/voice_check_medium.json, the copy audio/medium_check.py maps Quibby->Quibi): 1.00 x12, line 3 0.86
      ("NBCUniversal" one word), 9 0.92 ("1st"). VOICE FROZEN. words.json written.
- [x] scene.py; probes (scratch 157/p1-p3.jpg), strips of all big moves (scratch 157/strips1_0/1.jpg)
- [x] make_score.py, final_steps.sh, meta.json (scratch 157/tools/make_meta.py), credits.md, photos.json
- [x] final #1 (1252 frames, render 320 s): 29 frames (scratch 157/fin1/sheet0-1.jpg, crops1.jpg). Fixes: digits on the
      slate fade in whole (no left-to-right wipe through a partial date); the lesson's arrow / can block / THEN SPEND
      BIG land on 'before' / 'spend' (they had come only as the camera left); thumb_cut 1.0 (0.655 left a seam).
- [x] final #2 (1252 frames, render 325 s + captions 82 s): 28 frames (scratch 157/fin2/sheet0-1.jpg): clean. Loop seam
      3.08/255 mean (grain only). Mix -15.0 LUFS, true peak -1.6 dBFS, ducked music stem -34 LUFS.
      Whole-mix medium.en beam 5: word for word except the whole-file pass hears "With a twist" for "The twist?" at
      29.3 s; slices of the mix (27-32 s, 22-34 s) and of the narration hear "The twist?" (a decoding artifact).
      Still moved the riser, the shimmer and the score's swell/hum off "The twist?" (re-mix only: sfx + score + mix,
      remuxed into out/final.mp4, captions re-burned; scratch 157/mixcheck3.log).
- [x] film_spec.py -> pipeline/specs/157_quibi_1_75_billion.json, output/157_quibi_1_75_billion.mp4 (= out/final_captions.mp4,
      98 MB), output/157_quibi_1_75_billion_thumb.png (1.28 MB, 810x1440; thumb_t 1.6 = the hook frame, thumb_cut 1.0)
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav); out/final.mp4 + final_captions.mp4 kept

To rebuild sound + film: films/157_quibi_1_75_billion/final_steps.sh, then tools/film_spec.py.
No shared tool changed (audio/medium_check.py is a copy of films/123_start_early/audio/medium_check.py with the
respelt name mapped back: Quibby -> Quibi).
