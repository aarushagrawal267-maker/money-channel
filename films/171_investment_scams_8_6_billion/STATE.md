# 171_investment_scams_8_6_billion: FINISHED (28 Dec 2026)

NEW topic (pillar financing_traps, currency USD). Airs Sun 17 Jan 2027 18:30 IST (Sun 17 Jan, 8:00 am ET).
Brief: /tmp/claude-0/s/304593061043/scratchpad/brief171.txt. Scratch: /tmp/claude-0/s/304593061043/scratchpad/171/.
Not uploaded, not scheduled, not committed (audio/takes, audio/*.json, narration, fonts/ not in git yet: commit them
so the frozen voice survives a machine change; also the new asset assets/photos/fbi_ic3_2025_report_p8_losses.*).
Title: "Investment Scams: Americans Lost $8.6 Billion in 2025" (53 characters, the working title).

## Look: THE WHARF AT NIGHT
A lobster wharf after the boats are in, seen from straight above: wet weathered dock planks across the frame with
black water in the gaps, one warm sodium lamp pool per working spot and cold blue night between them; green
vinyl-coated wire traps (a twine funnel head that lets money in, a parlour it cannot leave), gold coins, one yellow
polypropylene rope tying the board together, the FBI report page and a phone in clear dry bags, three high-flyer
marker buoys whose red flags snap open, the lesson in white deck paint (cut by the plank gaps). Type: Anybody,
Mohave, Stardos Stencil, Figtree (the drawn app). TRUE SCALE hero: a spare panel of trap wire, 1 square = $1 million,
20,877 squares (116 x 180, last row 3 short) = all 2025 losses reported to IC3; 8,649 painted red = investment fraud
(41%); 7,228 hatched gold = crypto investment fraud.

## Progress
- [x] research: ic3.gov 2025 report PDF (scratch 171/src/ic3_2025.pdf), SEC red-flags checklist PDF (2020), FTC
      crypto-scams page (May 2022); every lead confirmed; The Block's $11.37B crypto-related figure not used
      (facts.py docstring); IC3 p.24: ~$1.6B of all losses came from non-US complainants -> screen says
      'REPORTED TO THE FBI', description explains
- [x] facts.py, make_script.py -> script.json (114 words, 14 lines, 4 takes); beats lint 0 warnings
- [x] P01 = assets/photos/fbi_ic3_2025_report_p8_losses (crop of the report's p.8 table, public domain, new asset
      + .json credit)
- [x] early voice test (scratch 171/voicetest): 'Then a tax' heard 'then attacks' -> 'Then taxes.'
- [x] voice v1 FROZEN (37.10 s timeline): small.en all 14 lines 1.00; medium.en beam 5 (audio/voice_check_medium.json)
      all 1.00 except line 7 0.93 ('with a friendly' heard 'with the friendly'; article only); words.json written
- [x] fonts (fonts/LICENSES.txt), make_board.py (planks, shadows), scene.py; probes p1-p7, strips (scratch 171/);
      edge audit (scratch 171/tools/edges.py) 0 issues; figure audit (171/tools/audit.py): all from facts.py,
      each lands on/after its word
- [x] make_score.py (D minor 84 bpm: harbour, bell buoy, drone/pad, Karplus-Strong plucks, coin clinks, tick runs,
      flag snaps, riser, dark hit), final_steps.sh, make_meta.py -> meta.json, credits.md
- [x] final #1 (1113 frames, render 349 s + captions 81 s): 28 frames (scratch 171/fin1_a.jpg, fin1_b.jpg), crops
      (crops1.jpg). Found: B2 pull-back still moving when $20.9B landed (heading/labels cut at the left mid-move) ->
      the whole panel is framed before 'twenty'; a hook coin crossed the date row -> coins fly in at trap height;
      ~1 s empty statement gaps in C -> shorter
- [x] final #2 (render 346 s): 30 frames (fin2_a/b.jpg) clean; loop seam 3.4/255 mean, 0.64 after a 6 px blur
      (grain only); music stem -35.9 LUFS (low) -> +2.5 dB; B2 heading faded in 0.1 s before the camera settled
- [x] final #3 (1113 frames, 37.10 s, render 375 s + captions 83 s; mix -15.0 LUFS, music stem -33.4 LUFS): 27 frames
      (fin3_a.jpg, fin3_b.jpg) + crops (crops3.jpg): clean (no text cut at the edges at rest, caption band empty,
      top margin clear, every figure lands on/after its word)
- [x] thumbnails compared (scratch 171/thumbs.jpg, cut 0.67 vs 1.0): the re-centred one shows a dark band at the top
      -> thumb_t 1.6, thumb_cut 1.0
- [x] film_spec.py -> pipeline/specs/171_investment_scams_8_6_billion.json, output/171_investment_scams_8_6_billion.mp4
      (= out/final_captions.mp4, 83 MB), output/171_investment_scams_8_6_billion_thumb.png (1.58 MB, 810x1440);
      upload body 2,610 bytes (checked with pipeline/upload.build_body, nothing sent)
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav); out/final.mp4 + final_captions.mp4 kept

To rebuild sound + film: films/171_investment_scams_8_6_billion/final_steps.sh, then python3 make_meta.py 1.6 1.0 and
tools/film_spec.py. No shared tool changed (audio/medium_check.py is a copy of
films/123_start_early/audio/medium_check.py). New shared asset: assets/photos/fbi_ic3_2025_report_p8_losses.jpg/.json.
Check: the voice and title say 'Americans' (the FBI's own framing); IC3 p.24 says ~$1.6B of all 2025 losses came
from complainants outside the U.S. (not split by crime type) - the screen says 'REPORTED TO THE FBI' and the
description says so.
