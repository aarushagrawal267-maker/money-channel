# 128_costco_hot_dog: state (resume from here)

Remake of 075_costco_hot_dog ("Why Is the Costco Hot Dog Still $1.50? The Real Reason"). Pillar business
(remake_queue), USD, global viewer. Airs Sat 2 Jan 2027 22:30 IST (noon ET). No new research: facts.py copies the old
spec's constants, source comments and asserts unchanged (only its print moved under __main__); every on-screen string
is pinned there.

## Look: THE COLD STORE
A walk-in freezer at night, seen straight on: a wall of embossed steel cold-store panels (3 bays x 3 tiers), frost
crusting the seams and the foot of each tier, frosted refrigerant pipes along the tiers, caged vapour-proof lamps,
slow cold vapour. The price is FROZEN: the real photo of a hot dog and soda sits inside a block of clear ice. Inflation
is HEAT: five glass thermometers on one dollar scale fill with ember. The membership is the card that opens the
cold-store door (a plain MEMBER card, no logo) and its green light. Colours: frost white ink, ice cyan (the frozen
price), ember orange (inflation), member green (the membership money). Fonts: Big Shoulders Stencil (stencilled wall
lettering, figures), Big Shoulders (engraved nameplate, clean figures), Encode Sans Condensed (labels, notes), Space
Mono (stock tags, scale numerals), Bebas Neue (captions).
Not used before: no freezer / ice / frost / thermometer world in films 077-127, L018-L026 (STATE.md + scene.py
grepped for freezer, frost, ice block, cold room, cold store, thermometer, icicle: only 107's "frosted" glass
lettering). No pallet racking (124), no counter or diner (103, 127).

## Script (12 lines, 119 spoken words, one line per take) -- see script.json
1 Costco's hot dog and soda: $1.50 since 1985. Why? / 2 Adjusted for inflation, that's about $4.50 in 2025. /
3 Ex-CEO Craig Jelinek recalls asking co-founder Jim Sinegal to raise it. / 4 His reported reply: raise it, and I'll
kill you. Figure it out. / 5 Costco's CEO said it won't change while he's around. / 6 But here's the catch: the hot
dog isn't the real product. The membership is. / 7 Fees brought in $5.9 billion in fiscal 2026. / 8 That's equal to
about half of Costco's operating profit, / 9 from 84.1 million paid members. / 10 The lesson: when something's cheap
on purpose, ask what it's really selling. / 11 Here, it's the membership. / 12 The hot dog just brings you in.
(loops into 1). script.json is written by scratch 128/make_script.py; meta.json by scratch 128/make_meta.py.

## Layout (scene.py)
Bays x = C0 / C1 / C2, tiers y = R0 / R1 / R2. A (C0 R0) hook, lesson and loop; T (C0 R1) five thermometers;
B (C0 R2) the two stock tags + the frosted panel with the reply; C (C1 R2) the nameplate + the sign photo; D (C1 R1)
the door + card reader; F (C1 R0) $5.9B; G (C2 R0) the two sight-glass gauges; M (C2 R1) 84.1M; X (C2 R2) the
evaporator (decor). Camera: A -> T -> B -> C -> D -> F -> G -> M -> pull back over the whole cold store -> A.

## Progress
- [x] facts.py, script.json (+ fact_notes), meta.json, photos.json (P01 costco_hot_dog_soda GoToVan, P02
      costco_food_court_hot_dog_sign basykes cropped to the sign; both CC BY 2.0), fonts/ + LICENSES.txt; beats lint 0
- [x] voice (Chatterbox, 25 Dec, first build): 40.07 s. small.en: 1.00 on every line but 3 (0.92: "Jelenek" spelling);
      medium.en beam 5 (audio/medium_check.py -> audio/voice_check_medium.json): all 12 lines 1.00, word for word,
      "Jelinek" and "Sinegal" as written. Kept. word_times.py -> audio/words.json
- [x] make_board.py (steel.png stucco emboss, frost.png, ice.png), scene.py; 3 probe rounds + strips of every move;
      edge check (scratch 128/tools/edgecheck.py): 0 issues at rest
- [x] make_score.py (cold-store pulse + pad + glass bells + tick, 64 beats = the film, stop under the reply, warm
      from "membership"): stem -18.8 LUFS, TP -6.0; final_steps.sh
- [x] final #1 (427 s render + ~90 s captions, 40.03 s video, 1201 frames): 18 frames of out/final_captions.mp4
      checked (scratch 128/fin1a-b.png) + full-res crops (crops1.png); seam blurred mean diff 0.63/255, p99 3 (grain);
      mix -14.9 LUFS, TP -1.6 dBFS, no clipping, ducked music -32.1 LUFS; whole mix small.en beam 5 word for word
      (digits vs words, "Jelenek" spelling, "hot dog 'n' soda" heard as "in"). Fixed after it: THE CATCH stencil on the
      door on 'catch' (the door was bare for ~1.7 s), the green line from the reader now ends in a junction lamp under
      $5.9B (F's lower half was bare), the thermometer scale stops at $4 (the $5 row crowded the source line)
- [x] final #2 (423 s render): 26 frames checked (scratch 128/fin2a-b.png). Fixed after it: in line 8 the
      OPERATING PROFIT gauge was still filling when ABOUT HALF landed; it now fills from the line start and is full
      (and $11.7B lands) 0.3 s before 'half'
- [x] final #3 (430 s render + ~90 s captions, 40.03 s video, 1080x1920, 1201 frames): 27 frames of
      out/final_captions.mp4 checked (scratch 128/fin3a-b.png) + full-res crops (crops1.png top margins, crops3.png
      caption band): top text >= 7 % at rest, caption band plain dark steel, nothing readable right of 88 % / left of
      5 % at rest, placeholders until spoken, figures land whole, no near-empty stretch of 1.5 s; edge check 0 issues;
      loop seam blurred mean diff 0.63/255, p99 3 (grain only); mix -14.9 LUFS, TP -1.6 dBFS, no clipping, ducked
      music -32.1 LUFS; whole mix small.en beam 5 word for word but number formatting, "Jelenek", "hot dog 'n' soda"
      heard as "in", and "from 84.1" heard as "around 84.1" (line 9 cut out of the mix: small.en and medium.en both
      hear "from 84.1 million paid members")
- [x] credits.md (hand-written, copied from scratch 128/credits.md AFTER final)
- [x] film_spec.py -> pipeline/specs/128_costco_hot_dog.json, output/128_costco_hot_dog.mp4 (98 MB),
      output/128_costco_hot_dog_thumb.png (1.62 MB, 810x1440 after the tool's size cap, thumb_t 0.1, thumb_cut 1.0;
      0.655 compared: it re-centres the hook but leaves a hard seam over the top band and cuts the riser pipe, so 1.0;
      read at 270x480). upload.build_body() dry run (nothing uploaded): description 2,865 bytes, 11 tags
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav); out/final.mp4 +
      out/final_captions.mp4 kept

DONE 25 Dec 2026 (not uploaded, not scheduled, not committed: audio/takes and fonts/ are NOT in git yet).
To rebuild the sound or the film: final_steps.sh (= tools/film_build.sh final with make_score.py and
`mix_soundtrack.py --music audio/score.wav --music-db -4 --sfx-db -6 --duck-ratio 4 --duck-threshold 0.03
--music-eq-dip 4 --fade-in 0.02 --fade-out 0.02`), then copy credits.md back from scratch (or keep this one: the
final step's fetch_commons.py credits overwrites it) and run tools/film_spec.py. No shared tool changed.

## Notes
- Scratch: /tmp/claude-0/s/304593061043/scratchpad/128/ (fonts/, tools/ = 127's review tools, make_script.py,
  make_meta.py, vtest/ = the pronunciation test: medium.en heard "Jelinek" and "Sinegal" as written; respellings
  "Jellinek"/"Sinnegal" were heard as "Senegal", so the real spellings stay).
- Old spec 075 only read, never run as is (its localizations were read by exec'ing the part before its json.dump,
  in memory). Do NOT upload / schedule / commit.
