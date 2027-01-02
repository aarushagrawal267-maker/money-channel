# 191_campa_cola_comeback: FINISHED (2 Jan 2027 UTC)

NEW topic (pillar case_study, currency INR). Airs Sun 24 Jan 2027 18:30 IST (Sun 24 Jan, 8:00 am ET).
Brief: /tmp/claude-0/s/304593061043/scratchpad/brief191.txt. Scratch: /tmp/claude-0/s/304593061043/scratchpad/191/
Not uploaded, not scheduled, not committed.
Title: "Campa Cola Comeback: ₹22 Crore Buy, ₹4,700 Crore Sales" (54 characters, the working title).
L013_dhirubhai's working title (pipeline/queue.json): "Dhirubhai Ambani: How Reliance Was Built (India story)": no overlap.

## Research (2 Jan 2027): see facts.py docstring
- Tribune/PTI (31 Aug 2022) opened: "estimated to be around Rs 22 crore", "said sources" -> REPORTED.
- ril.com answered curl: Q4 FY26 results presentation (24 Apr 2026), slide 31: "Campa brand has achieved ₹4,700+ Cr
  gross sales in FY26 making it India's 4th largest carbonated soft drinks brand"; slide 33: greenfield plants in 12 states.
- 1977 / 1993 / Pure Drinks / relaunch / price: Tribune-PTI 2025, Open Magazine 2022, Business Today 2017 + 2023,
  Deccan Herald 2023 + 2026, Atlas Obscura 2019 (all opened with curl). business-standard.com and theprint.in refused:
  nothing rests on them. No figure rests on search-result text alone.

## Progress
- [x] facts.py (asserts), make_script.py -> script.json (123 words, 11 lines, 6 takes), beats lint 0 warnings
- [x] fonts copied: Khand Bold/SemiBold (121), Rajdhani Bold/SemiBold + Kalam Bold (166); get_fonts.py cond/hand
- [x] voice (Chatterbox): small.en 1.00 on 10 lines, line 6 0.96 ("And 2023" for "In 2023"); medium.en beam 5: 1.00 on
      all 11 lines (line 6 heard "In 2023"). Line 11 re-worded ("memory; price and reach" could be heard as a list) and
      re-voiced with --only T06_lesson: 1.00 / 1.00. 43.35 s. VOICE FROZEN. word_times.py -> audio/words.json
- [x] make_board.py textures (ply, powder, rosewood, dhurrie, paper, rshadow)
- [x] scene.py (THE CARROM BOARD AT NIGHT): 7 probe rounds + strips of every move (scratch 191/p*.jpg, strips1.jpg).
      Fixed: 1993 moved to the same top-left pocket as 1977 (no whip back and forth), Parle labels above the coins and
      fading as they move, the E grid 8 wide (clear of the centre circle) with a key coin printed before the figure
      lands (no empty frame), the NOT PROFIT stamp on a paper backing, the wedge under the key, overlaps in the D->A'
      and B->D transitions, ?TH placeholder, small print enlarged (Khand SemiBold)
- [x] checks: scratch 191/checks.py (rule 5 at 1080x1920 with stacked/side-by-side rows joined: 0; margins while
      resting: 0; near-empty: none) and the official sed'd rule5_short.py (tools/long_film/rule4.py): 0 echoes
- [x] make_score.py + final_steps.sh (mix -14.9 LUFS, music stem -32.5 LUFS, noise_scan 0/173 on the mix)
- [x] make_meta.py -> meta.json + credits.md (title 54 chars, description 3.5 KB, 6 localisations <= 58), LICENSES
- [x] final #1 (584 s render, 1300 frames): 24 frames + action frames reviewed: the COCA-COLA label rode the coin into
      the pocket (now stays put and fades), "1977" touched the corner arrow's crescent (B column moved down)
- [x] final #2 (716 s render, 1300 frames, 43.33 s, 1080x1920, 30 fps): 30 frames + full-res crops reviewed: clean.
      noise_scan 0/173; loop seam 2.63/255 raw, 1.06 blurred (grain); mix -14.9 LUFS, music stem -32.5 LUFS; rule 5: 0
      (checks.py and rule5_short.py); margins while resting: 0; near-empty: none
- [x] make_meta.py 1.0 1.0; film_spec.py -> pipeline/specs/191_campa_cola_comeback.json, output/191_campa_cola_comeback.mp4
      (= out/final_captions.mp4), output/191_campa_cola_comeback_thumb.png (810x1440, 1.34 MB; the frame-0 hook)
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav, audio/sfx_base.wav); out/final.mp4 +
      final_captions.mp4 kept

To rebuild sound + film: films/191_campa_cola_comeback/final_steps.sh, then python3 make_meta.py 1.0 1.0 and
tools/film_spec.py. No shared tool was changed. Commit audio/takes, audio/*.json, narration and fonts/ so the frozen voice
survives (not done: the brief says no commits).

## Look: THE CARROM BOARD AT NIGHT
A huge carrom board seen from straight above under one hanging bulb, on a faded cotton dhurrie: pale birch plywood
dusted with boric powder (coins wipe clean trails), rosewood frame, four net pockets, the board's own markings. The
story is printed on the board in carrom black and red; small print in graphite on torn score-pad slips; red wax pencil;
one rubber stamp. Coins act the story (black COCA-COLA coin pocketed in 1977, the red queen = CAMPA fills the gap, a
black-labelled striker pockets THUMS UP / LIMCA / GOLD SPOT in 1993, the queen greys, then comes home to the centre).
TRUE SCALE: one coin = ₹100 crore: FY26 gross sales = 47 coins; the reported ₹22 crore = a 22% wedge of one coin.
