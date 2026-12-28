# 176_spotify_18_years_profit: FINISHED (28 Dec 2026)

NEW topic (pillar business, currency USD; Spotify's figures in euros on screen). Airs Tue 19 Jan 2027 18:30 IST
(Tue 19 Jan, 8:00 am ET). Brief: /tmp/claude-0/s/304593061043/scratchpad/brief176.txt. Scratch:
/tmp/claude-0/s/304593061043/scratchpad/176/.
Not uploaded, not scheduled, not committed (audio/takes, audio/*.json, narration, fonts/ not in git yet: commit them
so the frozen voice survives a machine change).
Title: "How Spotify Makes Money: First Yearly Profit After 18 Years" (59 characters; the working title).
Length 40.17 s (final_captions.mp4, 1205 frames), 120 spoken words, 13 lines.

## Look: THE CONTROL ROOM AFTER THE SESSION
A large recording console at night, seen from straight above: slate-blue anodised channel strips with EQ knobs under
coloured caps, long-throw faders, green/amber/red LED ladders, red 7-segment readouts behind black glass (digits drawn
in code, proportional 1s), cream masking-tape scribble strips in black (and red) marker, cool room light with warm lamp
pools. True scale: 18 meter strips 2006-2023 (only the red floor LED lit: no full-year profit) + a 19th, 2024, that
climbs green; LED panels with 1 cell = EUR 100 million (FY2024 revenue 156.73 cells, top 11.38 green = net profit;
FY2025 171.86 cells, top 22.12 green); proportional fader scales for price (+20%) and staff (-21%).

## Research (28 Dec 2026) -- details and quotes in facts.py
- FY2024 net income EUR 1,138M, revenue EUR 15,673M, FY2023 net loss EUR 532M, MAUs 345M (2020) / 602M (2023), 7,261
  staff end 2024: Spotify Q4 2024 deck (SEC 6-K Ex 99.1, 4 Feb 2025). CONFIRMED. The lead's 'EUR 505M loss a year
  earlier' is FY2023's loss BEFORE tax: changed to the net loss EUR 532M.
- first annual profit: Spotify newsroom 4 Feb 2025 ('first full year of profitability'), Irish Times 4 Feb 2025
  ('first-ever annual profit', EUR 1.14 billion). CONFIRMED
- FY2025 net income EUR 2,212M, operating income EUR 2,198M, revenue EUR 17,186M (+10%), 290M subs, over $11B to the
  music industry: Q4 2025 deck (SEC 6-K Ex 99.1, 10 Feb 2026); MBW 10 Feb 2026 (EUR 2.2B operating). CONFIRMED
- over $11B to the music industry in 2025: Loud & Clear 11 Mar 2026 (and the Q4 2025 deck). CONFIRMED
- roughly two-thirds of revenue to rightsholders: Spotify for Artists royalties guide (undated). CONFIRMED
- founded 2006: Spotify 20-F 2024 ('Since our founding in 2006'). CONFIRMED (launch 2008 not used)
- staff 9,248 (end 2023, Q4 2023 deck, 6 Feb 2024) -> 7,261 (end 2024) = -21.5%; Variety 20.4% (its base 9,123 is the
  2023 average). CONFIRMED (Variety's page paywalls bots; its wording read from the search engine's copy)
- US Premium $9.99 -> $10.99 (Jul 2023) -> $11.99 (Jul 2024): TechCrunch 3 Jun 2024. CONFIRMED

## Progress
- [x] research, facts.py (asserts), make_script.py -> script.json (120 words, 13 lines); beats lint 0
- [x] voice test (scratch 176/voicetest, small.en): lines 1, 3, 6, 7, 10 all 1.00
- [x] voice (Chatterbox): small.en 1.00 on all 13 lines (audio/voice_check.json); timeline 40.29 s; words.json
      written; medium.en beam 5 (audio/voice_check_medium.json): 1.00 on all 13 lines. VOICE FROZEN.
- [x] fonts: mark (Permanent Marker), silk/silkb (Barlow Condensed SemiBold/Bold) copied from 142 (fonts/LICENSES.txt);
      make_board.py textures (alu, desk, tape, shadows)
- [x] scene.py; probes p1-p6 + strips (scratch 176/): fixed ghost 7-seg segments, tape collisions, the F stack cut at
      the right edge (clusters hidden until the camera arrives: It.away windows), line 3 frame (whole B), lesson
      legends (printed), proportional 7-seg '1', source lines colliding
- [x] make_score.py, final_steps.sh, make_meta.py -> meta.json, credits.md, photos.json (no photos, no recreations)
- [x] final #1: 20 frames + crops (fin1_a/b.jpg, crops1.jpg); noise_scan 1/160 (tick + click at 14.32; tick removed)
- [x] edge audit (scratch 176/tools/edges.py, rest frames): fixed hook rows cut at the top on arrival at B, B source
      line too wide, B readout half under the band, lesson tapes overlapping, lesson push into the top 7%, NOT JUST cut
      at the right edge in the glide -> 0 issues
- [x] final #3: 27 frames (fin3_a/b.jpg) clean, noise_scan 0/160; the glide went half empty -> G leaves at t_A - 0.6
- [x] final #4 (1209 frames rendered in 6 min; mix -15.0 LUFS, music stem about -33 LUFS): 20 frames (fin4_a.jpg)
      clean; noise_scan 0/160; edge audit 0; loop seam 2.5/255 mean (grain only); every figure lands on/after its word
- [x] thumbnails compared (thumbs.jpg): thumb_t 1.6, thumb_cut 0.67 (re-centred hook, no visible seam)
- [x] film_spec.py -> pipeline/specs/176_spotify_18_years_profit.json, output/176_spotify_18_years_profit.mp4
      (= out/final_captions.mp4, 74.2 MB), output/176_spotify_18_years_profit_thumb.png (1.46 MB, 810x1440)
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav); out/final.mp4 + final_captions.mp4 kept

To rebuild sound + film: films/176_spotify_18_years_profit/final_steps.sh (it deletes audio/sfx_base.wav itself),
then python3 make_meta.py 1.6 0.67 and tools/film_spec.py. make_score.py merges the console sounds (fader friction,
knob detents, LED-panel row ticks, button clunks) into audio/sfx.wav (24-bit, round-trip asserted; build_sfx's own
output kept as audio/sfx_base.wav). audio/medium_check.py is a copy of 175's. No shared tool was changed.
