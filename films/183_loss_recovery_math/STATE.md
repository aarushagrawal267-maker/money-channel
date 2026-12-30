# 183_loss_recovery_math: FINISHED (30 Dec 2026)

NEW topic (pillar markets, currency USD). Airs Thu 21 Jan 2027 22:30 IST (Thu 21 Jan, 12:00 pm ET).
Brief: /tmp/claude-0/s/304593061043/scratchpad/brief183.txt. Scratch: /tmp/claude-0/s/304593061043/scratchpad/183/.
Not uploaded, not scheduled, not committed.
Title: "Lose 50%, Need 100%: The Stock Market Recovery Math" (51 characters, the working title; differs from L008's
"What Actually Happens When You Buy a Stock").
Length 38.87 s (final_captions.mp4, 1166 frames), 124 spoken words, 12 lines, 5 takes.

## Look: THE CLIMBING WALL AFTER CLOSING
A tall indoor climbing wall seen straight on at night: textured charcoal plywood panels with a T-nut grid, muted resin
holds of other routes, birch volumes on the corner strips, chalk, blue crash mats along the foot, LED flood pools; the
S&P 500 is one route of safety-orange holds bolted at its real closes (9 Oct 2007 record, month-end closes, 9 Mar 2009
low, 28 Mar 2013 record) with a rope run through them. Money left = a green-painted panel; money lost = a hatched
red tape frame; white / green / red vinyl lettering (Bricolage Grotesque), dates in marker on orange route tape
(Shantell Sans). TRUE SCALE: height on the wall = money (1% of the old high = 40 px, floor = $0): at the low 43.2% was
left; that panel hoisted on top of itself 2.31 times (+100%, +31%) reaches the old high = +131%. No photos, no logos.

## Research (30 Dec 2026): see facts.py docstring
- S&P 500 closes, S&P DJI data via Yahoo Finance ^GSPC history (spglobal.com answers 403 here): 1565.15 (9 Oct 2007,
  highest close before 2008), 676.53 (9 Mar 2009, lowest), 1569.19 (28 Mar 2013, first close above). NPR 28 Mar 2013
  (read in its KUNC copy: "closing at 1,569 ... erased the record set on Oct. 9, 2007"); NBC/Reuters 31 Mar 2013
  ("record close of 1,569.19"); Stacker for Plus500, 11 Aug 2026 (56.8%, 517 days). Lesson: SEC asset-allocation guide
  (27 Aug 2009), Investor.gov bulletin (3 Oct 2022: margin). All leads confirmed; Stacker is dated (not undated) and
  has no index values (676.53 is from the closes).

## Progress
- [x] research, facts.py (asserts), make_script.py -> script.json; beats lint 0
- [x] voice (Chatterbox, 38.90 s): small.en 1.00 every line; medium.en beam 5 (audio/voice_check_medium.json) 1.00
      every line, every number heard right -> VOICE FROZEN; word_times.py -> audio/words.json
- [x] fonts (fonts/LICENSES.txt), make_board.py, scene.py; probes p1-p6 + strips (scratch 183/)
- [x] make_score.py, final_steps.sh (music -0.5 dB); make_meta.py -> meta.json, credits.md
- [x] final #1 reviewed (fin1/): +131% landed too late in line 6 -> camera pulls back at line 6, lands on 'hundred'
- [x] final #2 (287 s render): 24 frames (scratch fin2/sheet.jpg) + full-size crops clean; noise_scan 0/155 on
      final_captions.mp4 and on output mp4; mix -15.0 LUFS / -1.5 dBFS peak, music stem -33.4 LUFS; loop seam 2.4/255
      raw, 0.8 blurred (grain only)
- [x] thumbnail: thumb_t 1.2, thumb_cut 0.665 (hook re-centred; 1.0 and 0.68 compared: 0.68 showed half the source
      line); 1080x1920, 1.83 MB
- [x] film_spec.py -> pipeline/specs/183_loss_recovery_math.json, output/183_loss_recovery_math.mp4 (78.5 MB),
      output/183_loss_recovery_math_thumb.png
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav); out/final.mp4 + final_captions.mp4
      kept

To rebuild sound + film: films/183_loss_recovery_math/final_steps.sh, then python3 make_meta.py 1.2 0.665 and
tools/film_spec.py. make_score.py merges the small sounds into audio/sfx.wav (24-bit, round-trip asserted).
audio/medium_check.py is a copy of 123's. No shared tool was changed. Commit audio/takes, audio/*.json, narration and
fonts/ so the frozen voice survives.
Check: closes are price-index (no dividends; on screen); S&P DJI's own pages could not be opened from this machine.
Keep this Short 14+ days from the Nikkei "how long to recover" Short (brief's scheduling note).
