# 186_timeshare_24740: FINISHED, REVISED after review (2 Jan 2027 UTC)

NEW topic (pillar financing_traps, currency USD). Airs Fri 22 Jan 2027 22:30 IST (12:00 pm ET).
Brief: /tmp/claude-0/s/304593061043/scratchpad/brief186.txt. Scratch: /tmp/claude-0/s/304593061043/scratchpad/186/
(source text copies in src/). Not uploaded, not scheduled, not committed.
Title (working title kept): "Are Timeshares Worth It? $24,740, Then $1,550 Every Year" (56 characters).

## Research (2 Jan 2027): see facts.py docstring
- ARDA State of the Vacation Timeshare Industry 2026 Ed. (June 23, 2026; exec summary + full report opened):
  2025 average price per sale (developer sales) $24,740; average billed maintenance fee $1,550 per weekly interval
  equivalent (a year; incl. reserves, excl. taxes/special assessments); series 2021 $1,120, 2022 $1,170, 2023 $1,260,
  2024 $1,480, 2025 $1,550 (years confirmed on the chart). 17.5% NOT in the report -> dropped.
- Newer ARDA items (Financial Performance 2026, Jul 2026; H1 2026 Pulse, Aug 2026): different samples (5-8
  companies), no industry-wide update of either figure -> not used.
- FTC "Timeshares, Vacation Clubs, and Related Scams" (Dec 2023): fees rise with or above inflation; pay even if
  you don't use it; "might be hard, if not impossible, to sell"; "Don't assume you'll get back what you paid";
  "Start by contacting your timeshare company directly"; exit scams.

## Progress
- [x] facts.py (asserts), make_script.py -> script.json (123 words, 13 lines, 6 takes); beats lint 0 warnings
- [x] voice test of hard words (US, FTC, numbers): medium.en heard all right
- [x] fonts: Fredoka 650/700 (sand, sandb, sandc 75 wdth), Barlow Semi Condensed (lab/labs/labb), Source Serif 4
- [x] photo P01 family_beach_sunset (Weekend Wayfarers, CC BY 2.0)
- [x] voice (Chatterbox, 38.0 s narration, 37.90 s timeline): small.en (audio/voice_check.json) 1.00 on all 13 lines;
      medium.en beam 5 (audio/voice_check_medium.json) 1.00 on 12 lines, line 1 0.86 ("U.S." for "US": formatting).
      VOICE FROZEN. word_times.py -> audio/words.json
- [x] make_board.py (sand with wind ripples, wet sand, terry, paper, foam), scene.py (THE BEACH AT GOLDEN HOUR)
- [x] probes p0-p5 + strips of every move: fixed B4/D8/E10/E11/A6 headings cut at the top edge, year labels early,
      $0 on the axis heading, decor at frame edges (now in the corridor between the columns or beyond them), the
      pull-back (now the whole story laid out on the beach), frame 0 (THEN / dashed box / EVERY YEAR from t=0; the
      dashed box comes back for the last frame)
- [x] make_score.py (F-major groove, marimba, shaker, D-minor drone on the twist, stripe notes, surf in time with the
      sea; sand swish, cloth, paper, steps), final_steps.sh; SOUND_ONLY: mix -14.9 LUFS, peak -1.8, music -32.2 LUFS,
      noise_scan 0/151
- [x] make_meta.py -> meta.json + credits.md (title 56 chars, description 2.4 KB, 6 localisations <= 60)
- [x] final #1 (388 s render, 1137 frames, 37.90 s): 23 frames (scratch 186/fin1/, fin1_a.jpg, fin1_b.jpg) + full-res
      crops (crop1.jpg, crop2.jpg). noise_scan 0/151; near-empty scan (scratch 186/tools/scan.py): no run >= 1 s; loop
      seam 2.22/255. Found: terry-texture tile seams on the towels (modulate's overlapping tiles multiplied twice ->
      tiles now laid in their own layer; textures blurred with wrap), shells over card text (card 2's footer, the D
      card's "TAXES,"), envelope print peeking from the lower envelopes (only the top one is printed now)
- [x] final #2 (373 s render, 1137 frames, 37.90 s): 24 frames (scratch 186/fin2/, fin2_a.jpg, fin2_b.jpg) + full-res
      crops (crop4.jpg, crop5.jpg): towels, shells and envelopes clean. noise_scan 0/151; near-empty scan none; loop
      seam 2.23/255. Found: a 1-px dark line at the caption band's top edge (fractional layer edge) -> whole pixels
- [x] thumbnail preview: thumb_t 7.6, thumb_cut 1.0 (question, $24,740 towel, THEN $1,550 EVERY YEAR all sharp)
- [x] final #3 (436 s render, 1137 frames, 37.90 s, 1080x1920): 21 frames (scratch 186/fin3/, fin3_a.jpg, fin3_b.jpg):
      clean; band edge smooth. noise_scan 0/151 (final_captions.mp4 = output mp4); near-empty scan: none; loop seam
      2.23/255 (grain); mix -14.9 LUFS, peak -1.8 dBFS. Every on-screen figure comes from facts.py (asserted): $24,740,
      $1,550, 2021-2025 $1,120/$1,170/$1,260/$1,480/$1,550, +$15,500, 10 x $1,550 = $15,500, 1 week of 52 (13 x 4
      asserted), stripes 1-10 (asserted = YEARS), dates (2025, June 23, 2026, Dec 2023); "$0" is the axis label
- [x] make_meta.py 7.6 1.0 -> meta.json; film_spec.py -> pipeline/specs/186_timeshare_24740.json,
      output/186_timeshare_24740.mp4 (73.0 MB, = the captioned final), output/186_timeshare_24740_thumb.png (810x1440,
      1.71 MB)
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav); out/final.mp4 + final_captions.mp4
      kept

## Look: THE BEACH AT GOLDEN HOUR
A stretch of rippled golden sand from straight above, the sun low on the left and long shadows to the lower right, the
sea washing in at the bottom. Big words drawn deep into the sand (damp dark grooves, shadowed upper wall, sunlit rim,
heaped sand); small print on white resort keycards and on paper cards held down by shells; a beach umbrella,
footprints linking the clusters, a bucket and spade, flip-flops. Accent: turquoise (price) and coral (fees) towels.
TRUE SCALE: the turquoise towel is $24,740 long; the coral towel unrolls one stripe per year, each $1,550 on the same
scale (ten stripes = $15,500 = 62.7% of the price towel). The series towels share a second scale from $0.
Final pull-back: the whole story laid out on the beach, then back to the hook (last frame = first frame).

To rebuild sound + film: films/186_timeshare_24740/final_steps.sh, then python3 make_meta.py 7.6 1.0 and
tools/film_spec.py. audio/medium_check.py is a copy of 123's. No shared tool was changed. Commit audio/takes,
audio/*.json, narration and fonts/ so the frozen voice survives (not done: the brief says no commits).

## Revision after the coordinator's review (2 Jan 2027)
1. Line 5 re-voiced alone (it read "that level" right after $1,120): "Ten years at the 2025 fee: $15,500 more." (spoken
   "Ten years at the twenty twenty-five fee: fifteen thousand, five hundred more."), voiced with the same voice.json
   settings, trim and seed rule as tools/chatterbox_film.py (seed 1000*5 + attempt; attempt 0 = seed 5000 passed),
   script scratch 186/l5/voice_l5.py. small.en 1.00, medium.en beam 5 1.00. Spliced into audio/takes/T03_ten.wav (the
   pause + line 6 kept sample for sample) and written as audio/lines/seg05.wav; every other seg and take is
   byte-identical (md5 before/after in scratch 186/voice_backup/md5_before.txt, 186/md5_after.txt). split_takes was NOT
   re-run (it would re-cut the other lines); segments.json / voice_check.json entry 5 updated by hand;
   build_narration (--lead 0.3 --tail 1.2), make_beats, word_times.py, medium_check.py 5 re-run. 125 words; 38.39 s.
2. Fee chart: all five towels roll out from line 4's start (0.15 s apart); $1,120 lands on "eleven"; every bar is
   labelled by ~12.4 s and the camera holds until 13.44 s (E(4) + 0.12) before moving to the towels; the ARDA note
   keycard lands at ~11.9 s.
3. Description: the photo sentence removed (upload.py adds its own photo block); "Everything on screen except the
   holiday snapshot ... is drawn for this video" kept.
- [x] final #4 (451 s render, 1152 frames; final_captions.mp4 38.3 s): 19 frames (scratch 186/fin4_a.jpg, fin4_b.jpg)
      clean; the chart is fully labelled at 12.45 / 13.0 / 13.42 s, blur only from ~13.5 s. noise_scan 0/153;
      near-empty scan none; loop seam 2.23/255; mix -15.0 LUFS, peak -1.8 dBFS, music stem -31.0 LUFS.
      make_meta.py 7.6 1.0 + film_spec.py re-run: output/186_timeshare_24740.mp4 (75.7 MB, = the captioned final),
      thumbnail 1.71 MB (the same 7.6 s frame), spec description 2,313 bytes without the photo sentence.
      Intermediates deleted again (out/chunks, out/burn, out/probe, audio/mix_music.wav).
