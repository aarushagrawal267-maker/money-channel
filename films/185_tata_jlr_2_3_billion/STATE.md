# 185_tata_jlr_2_3_billion: FINISHED (2 Jan 2027 UTC)

NEW topic (pillar case_study, currency INR). Airs Fri 22 Jan 2027 18:30 IST (8:00 am ET).
Brief: /tmp/claude-0/s/304593061043/scratchpad/brief185.txt. Scratch: /tmp/claude-0/s/304593061043/scratchpad/185/
(source text copies in src/). Not uploaded, not scheduled, not committed.
Title: "Jaguar Land Rover: Tata Paid $2.3B. Was It a Bargain?" (53 characters; the working title "Ford Paid $5.2B, Tata
Paid $2.3B" added two different years' dollars without "in the money of the day", and the story changed with FY26).

## Research (2 Jan 2027): see facts.py docstring
- Newer JLR results CHANGE the story: FY26 (year to Mar 2026, published 14 May 2026) profit before tax and
  exceptional items £14m (FY25 £2.5bn), loss after tax £244m; latest quarter published before today Q2 FY27
  (Jul-Sep 2026, published 13 Nov 2026) £6m, exceptional items £530m, loss after tax £451m. Cyber attack: announced
  2 Sep 2025, phased restart 8 Oct 2025. US tariffs 27.5% -> 10% within a 100,000-car quota (May 2025 deal).
- Owner today: Tata Motors Passenger Vehicles Ltd (Tata Motors Ltd renamed 13 Oct 2025; demerger effective 1 Oct 2025).
- AP wording confirmed (NBC News copy, 25 Mar 2008): "Ford bought Jaguar for $2.5 billion in 1989 and Land Rover for
  $2.7 billion in 2000." -> "$5.2 billion, in the money of the day".
- Rs 9,747 crore from FRED DEXINUS 42.38 (2 Jun 2008), not the secondary Rs 9,200 crore.
- FY25 £2.5bn = $3.2bn at the FY25 average $1.2762/£; the 2008 price is $3.3bn in FY25 dollars (CPI-U) -> 96%:
  "nearly the whole price, even after inflation" (not "more than").
- Dropped: Business Standard (403; "largest acquisition"), "best under Tata" (JLR says "in a decade").

## Progress
- [x] research, facts.py (asserts), make_script.py -> script.json (125 words, 12 lines, 5 takes); beats lint 0
- [x] voice test of hard names (JLR, Tata Motors, Jaguar Land Rover, fiscal 2025): medium.en heard all right
- [x] voice (Chatterbox, 41.15 s): small.en (audio/voice_check.json) 1.00 on 9 lines; line 1 0.90 ("for for" for
      "Ford for"; medium.en hears "paid Ford for": right), line 5 0.92 (formatting), line 6 0.87 ("It's" for "its":
      homophone). medium.en beam 5 (audio/voice_check_medium.json): 1.00 on 9 lines, line 6 0.87 (It's/its), line 7
      0.77 ("cyberattack" one word), line 8 0.90 ("U.S."): formatting only. VOICE FROZEN. word_times.py -> words.json
- [x] make_board.py (film, crepe, pencil, shadows), scene.py (THE TAPE-DRAWING WALL AFTER HOURS)
- [x] probes p1-p4 + strips of every move (scratch 185/): fixed the car and tape rolls cut at frame edges (car moved
      up, rolls only by the car), D's and F's upper rows cut at the top edge when the camera drops (they now leave
      with t_off), E's two notes overlapping (two lines), F restructured (causes first, then £14M beside -£244M, then
      the scale: the camera drops to the ghost + sliver and holds ~1.2 s), the sheet seam and its tab running through
      B's note (seams now only down the gap between the columns), the half tick through a note, the ghost label on
      a tick, the stub hidden under the $0 tick (now drawn over it), F fading while the camera was still on it
- [x] make_score.py (A-minor pulse, felt-hammer figure; tape peel, presses, pencil, rip, ventilation),
      final_steps.sh; SOUND_ONLY mix -15.0 LUFS, music stem -32.7 LUFS, noise_scan 0/164 on audio/mix.m4a
- [x] make_meta.py -> meta.json + credits.md (title 53 chars, description 4.3 KB, 6 localisations <= 60)
- [x] final #1 (1234 frames, 41.13 s, ~11 min incl. captions): 23 frames (scratch 185/fin1/, fin1_a.jpg, fin1_b.jpg)
      + full-res crops (crop1.jpg). Near-empty scan (scratch 185/tools/scan.py): no run >= 1 s. Loop seam 2.33/255 raw,
      0.84 blurred (grain). Found: a masking-tape tab on the seam peeking in at the top right of left-column frames
      (seam moved to x 400, tabs narrower); tariff note now says "(US-UK DEAL, MAY 2025)" (the 10% came in later)
- [x] final #2: 25 frames (scratch 185/fin2/): the tab still peeked in when a cluster's zoom was height-limited ->
      seams and tabs removed (the grid alone is the wall's texture)
- [x] final #3: 24 frames (scratch 185/fin3/) clean; noise_scan 0/164; loop seam 2.32 raw / 0.83 blurred; found the
      OWNER TODAY rows landing as the camera left G -> they now land at the start of line 9 and G holds to L(10)
- [x] final #4 (1234 frames, 41.13 s, 1080x1920): 23 frames (scratch 185/fin4/, fin4_a.jpg, fin4_b.jpg) + full-res
      crops (crop4.jpg): clean. Near-empty scan: no run >= 1 s. noise_scan 0/164 (final_captions.mp4 and the output
      mp4). Loop seam 2.35/255 raw, 0.83 blurred (grain). Mix -15.0 LUFS, peak -1.6 dBFS. Every on-screen figure comes
      from facts.py (asserted) except the tick labels $0-$3B, the calendar's day numbers and "TO SCALE: 12.6 SQUARES"
      (asserted in scene.py against FORD_LOSS_2006_USD)
- [x] thumbnail: thumb_t 1.0, thumb_cut 1.0 (0.665 compared: grey bands above and below the re-centred hook, no
      bigger type); 810x1440, 1.47 MB
- [x] film_spec.py -> pipeline/specs/185_tata_jlr_2_3_billion.json, output/185_tata_jlr_2_3_billion.mp4 (66.6 MB, =
      the captioned final), output/185_tata_jlr_2_3_billion_thumb.png
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav); out/final.mp4 + final_captions.mp4
      kept

## Look: THE TAPE-DRAWING WALL AFTER HOURS
A car-design studio's full-size tape-drawing wall seen straight on at night: white drafting film with a faint blue
grid, a warm work lamp over each cluster and cool blue shade between them. Every word, bar and figure is laid in crepe
tape (black for words and prices, racing green for profits, signal red for losses and the question), notes and
sources in graphite pencil; a generic car outline in tape and spare tape rolls along the top (seen in the glide home).
TRUE SCALE: one grid square = $1 billion: the price tapes, Ford's loss running off the frame, FY25's $3.2B tape
beside the 2008 price's $3.3B in FY25 dollars, and FY26's ~$19M as a green sliver beside a pencil ghost of FY25.

To rebuild sound + film: films/185_tata_jlr_2_3_billion/final_steps.sh (it deletes audio/sfx_base.wav itself), then
python3 make_meta.py 1.0 1.0 and tools/film_spec.py. audio/medium_check.py is a copy of 123's. No shared tool was
changed. Commit audio/takes, audio/*.json, narration and fonts/ so the frozen voice survives (not done: the brief
says no commits).
