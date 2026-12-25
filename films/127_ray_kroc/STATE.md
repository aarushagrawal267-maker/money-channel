# 127_ray_kroc: state (resume from here)

Remake of 063_ray_kroc ("Did Ray Kroc Found McDonald's? The $2.7M Buyout"). Pillar founder (remake_queue), USD,
global viewer. Airs Sat 2 Jan 2027 18:30 IST (8 am ET); the long "How McDonald's Really Makes Money" follows on Wed 6
Jan (not mentioned on screen). No new research: facts.py copies the old spec's constants, source comments and
asserts unchanged (only its print moved under __main__); every on-screen string is pinned there.

## Look: THE SODA FOUNTAIN AFTER CLOSING
The back bar of a 1950s soda fountain at night, seen straight on (make_board.py: mirror.png smoked antique mirror,
steel.png engine-turned "jewelled" stainless, felt.png letter-board felt, check.png guest-check paper). Three bays x
three tiers: engine-turned pilasters, chrome rails with a pink neon tube under each, glass shelves, warm lamp
reflections in the mirror. Gold leaf painted on the mirror (Abril Fatface, sign-painter drop shade) for figures and
headings; white plastic letters pressed into black felt letter boards (Barlow Condensed) for the question, the menu,
the name and the lesson. Drawn chrome drink mixers (generic, profile), straight soda glasses filled with pink shake
(1 GLASS = $1M, to scale), a pale green guest check, an order-ticket rail, a CLOSED card, a felt board of 100 dots
(1 DOT = 1%). Colours: gold leaf / pink neon / cream on dark mirror. No arches, wordmark or packaging drawn.
Not used before: no soda fountain / diner / mirror / letter-board world in films 103-126, L022-L026 (STATE.md grepped
for soda, fountain, diner, formica, letter board, felt, marquee, neon, chrome).

## Script (12 lines, 124 spoken words, one line per take, 43.49 s) -- see script.json
1 A milkshake-mixer salesman bought McDonald's for $2.7 million. How? / 2 In 1954, Ray Kroc found a burger stand
using eight of his Multimixers. / 3 The McDonald brothers built it: nine items, made fast. / 4 Kroc, in his fifties,
became their franchise agent. / 5 In 1961, he bought them out: $2.7 million. / 6 A million each after tax, plus
$700,000 for taxes. / 7 The twist: the name went with the sale. Their original restaurant didn't. / 8 Renamed The
Big M, it closed after Kroc opened nearby. / 9 The brothers built it. Kroc scaled it. The brothers chose to sell. /
10 Today: over 45,000 McDonald's, about 95% locally owned. / 11 The lesson: when you sell, know exactly what you keep.
/ 12 All from eight milkshake mixers... (loops into 1). script.json is written by scratch 127/make_script.py.

## Layout (scene.py)
Bays x = 0 / 4800 / 9600, tiers y = 0 / 5600 / 11200 (rails at tier - 2900). A (C0 R0) hook + lesson board, B (C0
R1) 1954 / P01 / eight mixers, C (C0 R2) menu board, D (C1 R2) franchise agent / P02, E (C1 R1) guest check, F (C1
R0) glasses, G (C2 R0) name board / THE BIG M / CLOSED, H (C2 R1) tickets, I (C2 R2) 45,000+ / P03 / dots / 95%.
Camera: A -> B -> C -> D -> E -> F -> G -> H -> I -> pull back over the whole back bar (zoom 0.21) -> A (lesson) ->
B (eight mixers) -> A (last 0.6 s hold the frame-0 key frame by frame). Bands: dark mirror below 65.5 %, dark fade
above 6.1 %; fixed line at 68.4 %.

## Progress
- [x] facts.py (old constants + asserts verbatim, spoken forms, every on-screen string), script.json (+ fact_notes),
      photos.json (P01 kroc_multimixer_demo cropped to the print, no plaque/year; P02 des plaines replica; P03 tokyo;
      all CC BY 2.0), fonts/ + LICENSES.txt, meta.json (old title 47 chars, description 2,456 bytes, 11 tags, old
      localizations <= 57 chars)
- [x] voice (Chatterbox, 25 Dec, first build): 43.49 s. small.en: 1.00 on 1, 3, 5, 6, 7, 10, 11, 12; 0.86-0.93 on
      2 / 4 / 8 / 9 only from spelling ("multi-mixers", "50s", "Croc" = Kroc pronounced "crock"). medium.en beam 5
      (audio/medium_check.py -> audio/voice_check_medium.json): every line word for word (same spellings). Kept.
- [x] word_times.py -> audio/words.json
- [x] make_board.py, scene.py; 2 probe rounds + strips of every move; edge check (scratch 127/tools/edgecheck.py):
      0 issues at rest
- [x] make_score.py (vibraphone doo-wop shuffle + upright bass + brushes, 64 beats = the film, stop-time break on
      "The twist", darker on "closed"): stem -18.7 LUFS, TP -6.0, no energy above 4 kHz; final_steps.sh
- [x] final #1 (~600 s render + 94 s captions, 43.37 s video, 1301 frames): 35 frames of out/final_captions.mp4
      checked (scratch 127/fin1a-c.png); seam blurred mean diff 0.55/255, p99 3 (grain); mix -15.0 LUFS, TP -1.8 dBFS,
      no clipping, ducked music -32.1 LUFS; whole mix small.en beam 5 word for word (digits vs words, "multi mixers"
      only). Fixed after it: line 4 had a 1.3 s gap in the middle of the frame (FRANCHISE AGENT now on 'became'); line
      9's Napoli note showed only ~0.5 s before the camera left (now on 'chose', H held 0.2 s longer, tickets taller)
- [x] final #2 (608 s render + 92 s captions): 32 frames checked (scratch 127/fin2a-b.png); seam 0.55/255, p99 3.
      Fixed after it: line 10's RUN BY INDEPENDENT LOCAL OWNERS and the source line showed only while the camera was
      already pulling back (I now held to E(10) - 0.25, labels on 'ninety', the wall view 37.55-37.85 s, A at 'sell')
- [x] thumbnails compared (scratch 127/thumbs.png): thumb_t 0.1, thumb_cut 1.0 chosen (0.66 cuts the right pilaster
      off at both seams); read at 270x480
- [x] final #3 (506 s render + ~90 s captions, 43.37 s video, 1080x1920, 1301 frames): 31 frames of
      out/final_captions.mp4 checked (scratch 127/fin3a-b.png) + full-res crops (crops3.png): top text >= 7 % at rest,
      caption band plain dark mirror, nothing readable right of 88 % / left of 5 % at rest, placeholders until spoken,
      figures land whole, no stretch of >= 1.5 s near-empty; edge check 0 issues; loop seam blurred mean diff
      0.55/255, p99 3 (grain only); mix -15.0 LUFS, TP -1.8 dBFS, no clipping, ducked music -32.1 LUFS; whole mix
      small.en beam 5 word for word (digits vs words, "multi mixers" only; "Kroc" heard as Kroc)
- [x] credits.md (hand-written, copied from scratch 127/credits.md AFTER final)
- [x] film_spec.py -> pipeline/specs/127_ray_kroc.json, output/127_ray_kroc.mp4 (102 MB),
      output/127_ray_kroc_thumb.png (1.88 MB, 1080x1920, thumb_t 0.1, thumb_cut 1.0; read at 270x480).
      upload.build_body() dry run (nothing uploaded): description 3,263 bytes
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav); out/final.mp4 +
      out/final_captions.mp4 kept

DONE 25 Dec 2026 (not uploaded, not scheduled, not committed: audio/takes and fonts/ are NOT in git yet).
To rebuild the sound or the film: final_steps.sh (= tools/film_build.sh final with make_score.py and
`mix_soundtrack.py --music audio/score.wav --music-db -4 --sfx-db -6 --duck-ratio 4 --duck-threshold 0.03
--music-eq-dip 4 --fade-in 0.02 --fade-out 0.02`), then copy credits.md back from scratch (or keep the committed one)
and run tools/film_spec.py. No shared tool changed.

## Notes
- Scratch: /tmp/claude-0/s/304593061043/scratchpad/127/ (fonts/, tools/ = 126's review tools adapted, load.py,
  make_script.py, voice_build.log, medium.log)
- chatterbox_film.py --only rewrites audio/voice_check.json with only the re-voiced lines: merge with the old file.
- Do NOT upload / schedule / commit. Old spec 063 only read, never run (its localizations were read by exec'ing the
  part before its json.dump, in memory).
