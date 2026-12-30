# 182_sports_betting_10_percent: FINISHED (30 Dec 2026)

NEW topic (pillar financing_traps, currency USD). Airs Thu 21 Jan 2027 18:30 IST (Thu 21 Jan, 8:00 am ET).
Brief: /tmp/claude-0/s/304593061043/scratchpad/brief182.txt. Scratch: /tmp/claude-0/s/304593061043/scratchpad/182/.
Not uploaded, not scheduled, not committed.
Title: "How Do Sportsbooks Make Money? $10.16 of Every $100" (51 characters). The working title said $10.20; AGA's own
figure is a 10.16% hold, so the title, hook and voice say $10.16.
Length 38.8 s (final_captions.mp4, 1163 frames), 124 spoken words, 12 lines.

## Look: THE FIELD UNDER THE LIGHTS
An empty American-football field at night seen from straight above (a skycam): striped grass under floodlight pools,
white field paint for the markings and for every word (grass showing through the paint), oxblood end zones, a rubber
track round it; the accent is broadcast yellow (the TV "virtual" graphics: the house's band, its line, the tags),
losses in pylon orange; props: two blank paper bet slips, $10 clay chips, a plain coin. TRUE SCALE: 100 yards = every
$100 bet (1 yard = $1) = the year's $166.94 billion; the house's band runs 10.16 yards from the goal line (2024: a
ghost line at 9.18 yards). No logos, no photos.

## Research (30 Dec 2026): see facts.py docstring
- AGA Commercial Gaming Revenue Tracker CY 2025 (PDF, Feb 26 2026): $16.96B revenue (+22.8%), $166.94B handle
  (+11.0%), hold 10.16% (+98 bp -> 2024 9.18%). AGA release Feb 26 2026 (same). AGA release Feb 19 2025 (2024
  record $13.71B, 2023 record $11.04B -> 2025 is a record). FOX Sports vig explainer (updated Apr 27 2026): standard
  -110, risk $110 to win $100, break-even 52.38%. LSR vig page (updated Dec 14 2026): two bettors at $110, the book's
  cut $10. NCPG helpline page: 1-800-MY-RESET.
- Leads: ESPN blocked (headline matches AGA); Covers has no hold figure and no AGA research VP (replaced by the AGA
  tracker); LSR 263300 is dated 14 May 2026 and uses AGA's later $16.89B (State of the States, commercial only) but
  agrees on ~10.2% vs 9.2%; $78.7B commercial gaming confirmed, not used.

## Progress
- [x] research, facts.py (asserts), make_script.py -> script.json (124 words, 12 lines, 5 takes); beats lint 0
- [x] voice (Chatterbox, 38.80 s): small.en 1.00 every line; medium.en beam 5 (audio/voice_check_medium.json) 1.00
      every line, every number heard right ($10.16, $167 billion, $16.96 billion, 9.2%, $110, $100, $220, $210, ten,
      100, 50, $500) -> VOICE FROZEN; word_times.py -> audio/words.json
- [x] fonts (fonts/LICENSES.txt), make_board.py (turf, paint mask, marks.png = all the field's paint, chip, coin,
      slip), scene.py; probes p1-p7 + strips (scratch 182/): fixed A RECORD over the number, THE HOLD moved to the end
      zone, twist grid/tallies overlap, chart scale +-20%, glide clutter, chips bigger, winner chips beside the pile
- [x] make_score.py, final_steps.sh; make_meta.py -> meta.json, credits.md
- [x] finals #1-#3 reviewed (scratch fin1/fin2/fin3 sheets + crops): fixed WINNER band over SIDE A, loop seam (band
      sheen loops over DUR, note static from frame 0, last flash ends before the hold), chart label touching a yard
      number, B note too small (two lines), yard line through IF A WINS OR IF B WINS; added hook pulses
- [x] final #4 (351 s render): 17 frames (fin4.jpg) + crops clean (the -$500 column moved clear of the hash marks, no
      "=" sign); noise_scan 0/154 on final_captions.mp4 and on the output mp4; mix -15.0 LUFS, music stem -32.8 LUFS;
      loop seam 3.13/255 raw, 0.74 blurred (grain only)
- [x] thumbnail: thumb_t 1.2, thumb_cut 0.665 (hook re-centred; compared with 1.0); 810x1440, 1.79 MB
- [x] film_spec.py -> pipeline/specs/182_sports_betting_10_percent.json, output/182_sports_betting_10_percent.mp4
      (82.8 MB), output/182_sports_betting_10_percent_thumb.png
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav); out/final.mp4 + final_captions.mp4
      kept

To rebuild sound + film: films/182_sports_betting_10_percent/final_steps.sh (it deletes audio/sfx_base.wav itself),
then python3 make_meta.py 1.2 0.665 and tools/film_spec.py. make_score.py merges the small sounds into audio/sfx.wav
(24-bit, round-trip asserted). audio/medium_check.py is a copy of 123's. No shared tool was changed. Commit
audio/takes, audio/*.json, narration and fonts/ so the frozen voice survives.
Check: the 2024 hold 9.18% is computed from AGA's "+98 basis points" (spoken "nine point two"); AGA's later State of
the States 2026 gives $16.89B (commercial only) vs the tracker's $16.96B used here. The help line (1-800-MY-RESET) is
NCPG's current number as of 30 Dec 2026 (1-800-GAMBLER moved to another council in Sep 2025).
