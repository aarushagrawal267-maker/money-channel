# 177_step_up_sip_10_percent: FINISHED (29 Dec 2026)

NEW topic (pillar money_math, currency INR). Airs Tue 19 Jan 2027 22:30 IST (Tue 19 Jan, 12:00 pm ET); 18 days after
the 1 Jan start-early Short and 24 days after the 26 Dec save-for-$1M Short (14+ days kept).
Brief: /tmp/claude-0/s/304593061043/scratchpad/brief177.txt. Scratch: /tmp/claude-0/s/304593061043/scratchpad/177/.
Not uploaded, not scheduled, not committed.
Title: "Step-Up SIP: ₹10,000 a Month, ₹99 Lakh vs ₹1.97 Crore" (53 characters; the working title).
Length 41.6 s (final_captions.mp4, 1248 frames), 122 spoken words, 13 lines.

## Look: THE STEPWELL AT SUNRISE
A sandstone stepwell wall seen straight on at sunrise: honey ashlar courses, zig-zag flights of steps, warm low sun
from the upper left and cool shade below; polished black granite plaques set into the stone with gold-leaf and ivory
incised letters; red-ochre (geru) marks. TRUE SCALE: a stair of 20 sandstone steps, one per year, each step's height
= that year's monthly SIP (flat: all at ₹10,000; step-up: ₹10,000 -> ₹61,159); two pillars, 1 block = ₹1 lakh,
6 blocks a course: FLAT 24 plain + 74.93 gilded = 98.93; STEP-UP 68.73 plain + 128.19 gilded = 196.92.
Fonts: Halant Bold/SemiBold (incised figures), Martel Sans Bold/SemiBold (labels), Amita Bold (lime paint).

## Research (28 Dec 2026): facts.py docstring
- The leads are own calculations: re-done with exact fractions + a month-by-month loop; both CONFIRMED (₹98,92,554;
  ₹1,96,91,798; invested ₹24,00,000 / ₹68,73,000) under the lead's convention (1% a month, month-end payments).
- AMFI Mutual Funds Sahi Hai step-up SIP calculator (2025): its worked example is reproduced exactly with 1% a month
  and START-of-month payments; this film keeps month-end (said on screen; start-of-month = ₹99.9 lakh / ₹1.99 crore,
  noted in the description). Added: ₹11,000 / ₹12,100 / ₹61,159 a month (yr 2 / 3 / 20); flat SIP needs 16.9% ≈ 17%.

## Progress
- [x] research, facts.py (asserts), make_script.py -> script.json (122 words, 13 lines, 4 takes); beats lint 0
- [x] voice test (scratch 177/voicetest, small.en): all 10 hard lines 1.00
- [x] voice (Chatterbox): small.en 1.00 on all 13 lines (audio/voice_check.json); timeline 41.68 s; words.json
      written; medium.en beam 5 (audio/voice_check_medium.json): 1.00 on 11 lines; line 5 0.75 = 'lac' for 'lakh'
      (a spelling of the same word), line 7 '$61,000' (Whisper's own $; no currency is spoken) -> VOICE FROZEN
- [x] fonts (fonts/LICENSES.txt), make_board.py (wall with flights, grain, granite, gilt, shadows), scene.py
- [x] probes p1-p3 + strips (scratch 177/): stair first invisible against the wall (now a paler stone in a niche),
      tablets hidden behind the pillars (z), ghost placeholder dashes, missing ≈ glyph in Halant (Martel Sans),
      yr-20 tablet and labels showing early, header cut at the top / YR 20 in the right 12% (edge audit:
      scratch 177/tools/edges.py -> 0 issues), sky over the rim, the treads light up on line 4, water ripples
- [x] make_score.py (tanpura, pad, plucks: flat = one note x 20, step-up = +10% pitch per step; stone clacks,
      grind, drips, air), final_steps.sh, make_meta.py -> meta.json + credits.md
- [x] final #1 (render 1251 frames in ~5 min; mix -15.0 LUFS; music stem about -34.4 LUFS: -35.4 measured at -3.5 dB, then raised 1 dB): 24 frames (scratch 177/fin1_a.jpg,
      fin1_b.jpg), crops (crops1.jpg); noise_scan 0/166; loop seam 3.1/255 mean (grain only). Found: the lesson plaque
      held only dashes for ~1.6 s -> PAY RISE lands on 'salary', the arrow on 'pay'
- [x] final #2: 30 frames (fin2_a.jpg, fin2_b.jpg) + crops (crops2.jpg) clean; noise_scan 0/166; edge audit 0;
      every figure from facts.py, each lands on/after its word (dashes before)
- [x] thumbnail: thumb_t 1.6, thumb_cut 0.67 (re-centred hook plaque, 810x1440, 1.87 MB)
- [x] film_spec.py -> pipeline/specs/177_step_up_sip_10_percent.json, output/177_step_up_sip_10_percent.mp4
      (= out/final_captions.mp4, 87.5 MB), output/177_step_up_sip_10_percent_thumb.png
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav); out/final.mp4 + final_captions.mp4 kept

To rebuild sound + film: films/177_step_up_sip_10_percent/final_steps.sh (it deletes audio/sfx_base.wav itself), then
python3 make_meta.py 1.6 0.67 and tools/film_spec.py. make_score.py merges the stone sounds into audio/sfx.wav (24-bit,
round-trip asserted; build_sfx's own output kept as audio/sfx_base.wav). audio/medium_check.py is a copy of 123's.
No shared tool was changed. Commit audio/takes, audio/*.json, narration and fonts/ so the frozen voice survives.
