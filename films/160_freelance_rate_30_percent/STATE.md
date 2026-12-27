# 160_freelance_rate_30_percent: FINISHED (27 Dec 2026)

NEW topic (pillar earn_more, currency USD). Airs Wed 13 Jan 2027 22:30 IST (Wed 13 Jan, 12:00 pm ET).
Brief: /tmp/claude-0/s/304593061043/scratchpad/brief160.txt. Scratch: /tmp/claude-0/s/304593061043/scratchpad/160/.
Not uploaded, not scheduled, not committed (audio/takes, audio/*.json, narration, fonts/ not in git yet: commit them
so the frozen voice survives a machine change).
Title: "How Much Should You Charge Freelancing? Add the Hidden 30%" (58 characters; the working title).
Related shorts: 108 side income, 116 side hustle tax (titles differ). No related long film.

## Research (27 Dec 2026): see facts.py docstring and script.json fact_notes
- BLS ECEC news release, Wed 16 Dec 2026 (Sep 2026): private industry $47.39 per hour worked, wages and salaries
  $33.17 (70.0%), benefits $14.22 (30.0%); table 4 components (not shown as figures). CONFIRMED (WebFetch of
  ecec.nr0.htm and ecec.t04.htm; a search hit for archives/ecec_12162026.pdf, cited as the stable copy).
- IRS Topic 554 (updated 09 Nov 2026): 12.4% Social Security + 2.9% Medicare; 92.35% of net earnings. IRS SE tax page
  (updated 27 Nov 2026): "The self-employment tax rate is 15.3%."; 2026 limit $184,500 (description). CONFIRMED.
- Lead 3, workers' comp removed from ECEC from the Dec 2026 data: CONFIRMED in the release itself (description only).
- EXAMPLE, labelled on screen: 1 hour in 4 unbilled -> $47.39 / 0.75 = $63.19 (+$15.80; about 1.9x the $33.17 wage).
  The $47.39 already holds the employer's Social Security / Medicare share: nothing added twice (description says so).

## Look: BLACKLIGHT
A freelancer's matte-black desk at night lit by a UV lamp: white paper glows ice blue, highlighter ink (green, pink)
blazes, and invisible-ink figures appear where the UV beam passes (the hidden 30%). TRUE SCALE: 1 paper note = $1;
one hour worked = 47.39 notes (33.17 printed wages + 14.22 invisible-ink benefits that the beam lights green, 30%);
the freelancer's example rate adds 15.80 pink notes (63.19). Partial notes cut to size; outlines follow the cuts.
Fonts: Sofia Sans Extra Condensed (big/bigm), Sofia Sans Semi Condensed (note/noteb), Caveat Brush (mark).

## Progress
- [x] voice test (scratch 160/voicetest): all 8 trial lines 1.00 ("US" read as US; numbers fine)
- [x] facts.py, make_script.py -> script.json (110 words, 13 lines, 4 takes), beats 0 warnings
- [x] voice v1 (Chatterbox): small.en 1.00 x13; medium.en beam 5: line 11 heard "Price or time" (0.86), line 12
      "one hour and four" (0.92) -> re-worded ("Start with the whole package", "one hour out of four"), T04 re-voiced
      (--only T04_price, then KEEP_TAKES=1 voice): small.en 1.00 x13; medium.en 1.00 x12, line 3 0.89 ("U.S." spelling
      only). 38.84 s. VOICE FROZEN. words.json written. (v1 checks kept in scratch 160/voice_check*_v1.json)
- [x] fonts + fonts/LICENSES.txt; make_board.py (desk, paper, torch, marker, shadow, rshadow, rglow); scene.py
- [x] probes p1-p6, strips1 (scratch 160/): fixed hook layout (3-line question, label under 30%), HOUR spacing and
      framing (header fades as the camera goes to the tags), column B spacing (tag strings, timesheet under tags),
      pacing (notes sweep from the line start; SE labels on their words), margins (scratch 160/tools/margins.py: clean)
- [x] make_score.py (sub-bass, tine, plucks, ticks, UV lamp hum/starter, glass pings), final_steps.sh
- [x] make_meta.py -> meta.json (58-char title; description 2,637 bytes; es pt hi id de fr), credits.md, photos.json
- [x] final #1: 26 frames + crops (scratch 160/fin1_*.jpg, crops1*.jpg): EXAMPLE line too small -> two lines; a
      highlighter prop cut at the top of the HOUR frames -> moved.
- [x] final #2: 28 frames (fin2_*.jpg): the moved prop showed at the bottom of the hook frame -> removed. Whole mix
      (medium.en, beam 5): word for word (0.988; "U.S." spelling only).
- [x] final #3 (1165 frames, render 280 s + captions 73 s): 24 frames (fin3_*.jpg) + crops (crops3*.jpg): clean.
      Loop seam 3.0/255 mean (grain only); mix -15.0 LUFS, peak -1.5 dBFS, music stem -33.3 LUFS; 38.8 s.
- [x] film_spec.py -> pipeline/specs/160_freelance_rate_30_percent.json, output/160_freelance_rate_30_percent.mp4
      (= out/final_captions.mp4, 90 MB), output/160_freelance_rate_30_percent_thumb.png (1.40 MB, 810x1440;
      thumb_t 0.0 = the hook frame, thumb_cut 1.0)
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav); out/final.mp4 + final_captions.mp4 kept

To rebuild sound + film: films/160_freelance_rate_30_percent/final_steps.sh, then tools/film_spec.py.
No shared tool changed (audio/medium_check.py is a copy of films/123_start_early/audio/medium_check.py).
