# 188_jobs_no_degree_109910: FINISHED (2 Jan 2027 UTC)

NEW topic (pillar earn_more, currency USD). Airs Sat 23 Jan 2027 18:30 IST (Sat 23 Jan, 8:00 am ET).
Brief: /tmp/claude-0/s/304593061043/scratchpad/brief188.txt. Scratch: /tmp/claude-0/s/304593061043/scratchpad/188/
Not uploaded, not scheduled, not committed.
Title (working title CHANGED, see below): "Jobs Without a Degree: Elevator Installers' $109,910 Median" (59 characters).
The working title "Jobs That Pay $100K Without a Degree? ..." reads as the "six figures without college" promise framing the
brief rules out, so the title leads with the search phrase and says "median".

## Research (2 Jan 2027): see facts.py docstring
- BLS OOH elevator installers page (last modified Oct 29, 2026), electricians page (Nov 30, 2026), O*NET 2025 wage
  cross-checks, OEWS May 2025 release (all-occupations hourly median). All read with WebFetch/WebSearch.

## Progress
- [x] facts.py (asserts), make_script.py -> script.json (124 words, 12 lines, 6 takes), beats lint 0 warnings
- [x] fonts: Big Shoulders Display 800/600 (paint/paintl), Big Shoulders Stencil Display 800 (stencil),
      Archivo wdth 87.5 wght 700/500/600 (plateb/plate/labs)
- [x] voice (Chatterbox): small.en 1.00 on all 12 lines; medium.en beam 5 + figure check (audio/medium_check.py,
      audio/voice_check_medium.json): 1.00 on 10 lines, line 2 0.88 ("U.S." formatting), all figures heard right
      ($109,910, 2025, 24,700, 821,000, 63,190; line 5 "four-year" written as a word). 40.6 s. VOICE FROZEN.
      word_times.py -> audio/words.json
- [x] make_board.py textures (board-formed concrete, relief, brushed steel, paper), scene.py (THE HOISTWAY AT NIGHT);
      probes p1-p6 + strips of every move (scratch 188/): fixed lamps over text, text touching the rails (CW 2900),
      the stray ???,??? on line 4, line 8 'call' matched inside 'physically' (W nth=1), the car plate at the top edge
      on line 5 (plate now line 2 only), B/D5 clusters showing in later frames (they leave), L6/L7 framing, the right
      lane's rows cut at the H frame's edge, the loop (plate and rows leave before the last frame)
- [x] make_score.py (A-minor night-shift groove, plucks, spanner tink; spray, plates, rails, roller, diploma, hard
      hat, pager, car motor, lift chimes, shaft air), final_steps.sh; SOUND_ONLY: mix -15.0 LUFS, music -31.3 LUFS,
      noise_scan 0/162
- [x] rule-5 check (scratch 188/tools/rule5.py, rows joined in reading order, figures as #N): 0 lines with an echo
- [x] make_meta.py -> meta.json + credits.md (title 59 chars, description 2.2 KB, 6 localisations <= 60); fonts/LICENSES.txt
- [x] final #1 (463 s render, 1218 frames, 40.60 s): 30 frames reviewed (scratch 188/fin1_a.jpg, fin1_b.jpg) + full-res
      crops (full3.png); noise_scan 0/161; loop seam 2.6/255 (grain, uniform over the frame); mix -15.0 LUFS, peak
      -1.5 dBFS. Found: 1.1 s of heading alone on line 3 before the diploma (now lands on 'high school'); plates had no
      date (now BLS OOH · OCT 2026); 'IN CRAMPED SHAFTS' merged two BLS phrases (now 'IN CRAMPED SPACES').
      Thumbnail preview thumb_t 5.0: thumb_cut 1.0 (0.66 showed seams at the pasted edges)
- [x] final #2 (465 s render): 30 frames (scratch 188/fin2_a.jpg, fin2_b.jpg) + full-res crops (full3b.png). Found: the
      snap hook touching 'CRAMPED SPACES' (row moved down), which then widened the line-8 frame so the pillar's floor
      numbers were cut at its left edge (frame() got xmin: the numbers stay wholly out of frame)
- [x] final #3 (471 s render, 1218 frames, 40.60 s, 1080x1920, 30 fps): 18 frames (scratch 188/fin3.jpg): clean.
      noise_scan 0/161 (final_captions.mp4 = output mp4); loop seam 2.6/255 (grain, uniform); mix -15.0 LUFS, peak
      -1.5 dBFS; rule-5 check 0 lines; every on-screen figure from facts.py (asserted): $109,910, MAY 2025, $158,890,
      $59,270, floors G..24 + $50K/$100K/$150K (1 floor = $10,000), YEAR 1-4, 100% / ABOUT 50%, OCT 2026, 24 HOURS A
      DAY, 24,700, 821,000 (bars to one scale, 3.0%), $63,190, JOBS 2025
- [x] make_meta.py 5.0 1.0 -> meta.json + credits.md; film_spec.py -> pipeline/specs/188_jobs_no_degree_109910.json,
      output/188_jobs_no_degree_109910.mp4 (71.0 MB, = the captioned final), output/188_jobs_no_degree_109910_thumb.png
      (810x1440, 1.53 MB; thumb_t 5.0: question, $109,910, ELEVATOR INSTALLERS, US MEDIAN PAY · MAY 2025, the car plate;
      thumb_cut 1.0)
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav, audio/sfx_base.wav); out/final.mp4
      + final_captions.mp4 kept

To rebuild sound + film: films/188_jobs_no_degree_109910/final_steps.sh, then python3 make_meta.py 5.0 1.0 and
tools/film_spec.py. audio/medium_check.py is a copy of 123's with a figure check added. No shared tool was changed.
Commit audio/takes, audio/*.json, narration and fonts/ so the frozen voice survives (not done: the brief says no
commits).

## Look: THE HOISTWAY AT NIGHT
Inside a two-car lift shaft of a tower going up, seen straight on at night: board-formed concrete (form-board grain,
tie-hole cones, a pour line at every floor), oiled steel guide rails on brackets, fishplates, plumb wires, stencilled
floor numbers on the pillar between the lanes, caged work lamps clamped to the rails throwing warm pools into cool
dark. Big words sprayed in white marking paint (pores show through); the elevator installers are hi-vis lime, the
electricians signal blue; small print engraved in brushed-steel plates; two generic cars with hazard-striped toe
boards. TRUE SCALE: one floor = $10,000 a year: the right car's roof is parked at floor 10.99 ($109,910) from frame 0;
the 10-90 range painted up the pillar (5.93 to 15.89); in the chart the left car rides up to 6.32 ($63,190) while both
lanes' rails light up from the ground to the cars. Camera: hook -> drop 10 floors to the ground landing -> pull back
to the range -> down the lane (apprenticeship) -> ride up past the hook (the catch) -> across (jobs) -> pull back to
the chart -> the lesson -> glide home (last frame = first frame).
