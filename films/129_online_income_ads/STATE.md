# 129_online_income_ads: state (resume from here)

Remake of 073_online_income_ads ("Make $10K a Month Online? What FTC Data Shows"). Pillar earn_more (remake_queue),
USD, global viewer. Airs Sun 3 Jan 2027 06:30 IST (Sat 2 Jan, 8 pm ET). No new research: facts.py copies the old
spec's constants, source comments and claim asserts unchanged (print moved under __main__; the old retention asserts
run on the new script.json); every on-screen string is pinned there.

## Look: THE BILLBOARD
A roadside billboard at night on a tall timber tower above a dark valley. The front is the glossy, floodlit promise:
an invented, generic ad (MAKE $10K A MONTH ONLINE!, the beach photo, a gold cut-out "winner"), tagged AN AD'S PROMISE.
Under the catwalk hangs a plywood notice board where plain paper notices get pasted (the truth: <$84 A MONTH). Down
the tower, the FTC staff numbers on paper and plywood. On "survivorship bias" the ad's paper strips peel off and,
through the bare frame, the moon lights a valley full of tiny figures: everyone who tried. At the end the ad is
pasted back over the truth (the loop). Colours: sodium gold (the promise), moonlight blue-white (the data and the
crowd), notice red (the $0, the losses). Fonts: Anton (the ad), Libre Franklin (notice figures/headings), Archivo
Narrow (labels, notes), Yellowtail (ad tagline), Bebas Neue (captions).
Not used before: no billboard / scaffold / tower / crowd world in films 077-128, L018-L026 (STATE.md + scene.py
grepped for billboard, scaffold, carnival, marina, backdrop: none).

## Script (12 lines, 124 spoken words, one line per take) -- see script.json (written by scratch 129/make_script.py)
1 Make $10,000 a month online? Most MLM participants made under $84. / 2 FTC staff studied 70 income statements from
multi-level marketing companies. / 3 Most participants made $1,000 a year or less. / 4 Under $84 a month, maybe before
expenses. / 5 In at least 17 of them, most made nothing at all. / 6 So why do the ads look real? / 7 Survivorship bias:
you see the few winners, not everyone who quit. / 8 Even the statements spotlight big earnings by a small few. /
9 Reported losses to job and business opportunity scams: over $750 million. / 10 New year, new side hustle? Real
online work exists. / 11 Before you pay for any opportunity, ask for the median earnings after expenses. / 12 Because
the $10,000 is the exception, not the rule. (loops into 1). meta.json by scratch 129/make_meta.py.

## Layout (scene.py)
x = 0 is the tower's centre line. A: the face (FX0..FX1 = +-1850, FY0..FY1 = -6400..-3700), cut-out at x 1300, apron
with the small print, catwalk + 3 floodlights; P (notice board, -3260..-1480) under it with sheets P0 (frame 0) and
P1..P5 pasted on top (lines 6, 7, 8, 9, 11), all peeled off on "rule". Behind the face: sky above Y_H = -5300, the
valley crowd (crowd.png) below it, faded in with the moon (line 7 .. line 12). Tower panels: S (y 1100: 70 sheets,
lines 2 and 5), M (y 7900: a month, line 4), Y (y 14200: a year, line 3). Camera: A -> S -> Y -> M -> S -> A -> peel +
pull back (boxWide) -> A -> P -> crowd close-up (boxCrowd) -> A (test pasted on the face) -> A = frame-0 key (held
the last 0.6 s with the wobble cancelled, as 128).

## Progress
- [x] facts.py, script.json, meta.json, photos.json (P01 beach_hammock_palms, Lost In The RP, CC BY 2.0, cropped),
      fonts/ + LICENSES.txt; beats lint 0 warnings; Chatterbox pretest (scratch 129/vtest): F-T-C, M-L-M, survivorship
      bias, median, eighty-four dollars, seven hundred fifty million all heard right by medium.en
- [x] voice (Chatterbox, 25 Dec): 43.33 s. small.en 1.00 on lines 3-12 but 5; lines 1-2 0.78/0.82 only because
      "M-L-M"/"F-T-C" are written with hyphens (heard word for word "MLM", "FTC"). Line 5 was heard "And at least..."
      by small.en and medium.en: re-voiced (--only T05_zero) with spoken "In at least seventeen of them... most made
      nothing at all." (text unchanged): medium.en beam 5 now "In at least 17 of them, most made nothing at all."
      (small.en still hears "and"). medium.en (audio/medium_check.py -> audio/voice_check_medium.json): every line word
      for word (line 2 0.67 = "multilevel" written as one word). word_times.py -> audio/words.json
- [x] make_board.py (wood, ply, paper, field, crowd), scene.py; 4 probe rounds + strips of every move
      (scratch 129/strips_a.jpg, strips_b.jpg); edge check (scratch 129/tools/edgecheck.py): 0 issues at rest
- [x] make_score.py (jingle C | Am F Dm E ... stop on "Survivorship" | Am F C G valley | C G jingle back), final_steps.sh
- [x] final #1 (434 s render + 95 s captions, 43.23 s, 1297 frames): 28 frames of out/final_captions.mp4 checked
      (scratch 129/fin1a-b.png) + full-res crops (crops1.png: top text >= 7 %, caption band empty); loop seam blurred
      mean diff 1.15/255, p99 4 (grain only: seam_diff.png); mix -15.0 LUFS, TP -1.5 dBFS, no clipping, ducked music
      -31.5 LUFS; whole mix small.en beam 5 word for word but number formatting (incl. "In at least 17"). Fixed after it:
      THE FEW WHO WON now stays through line 8 (with EVERYONE WHO TRIED); line 10 labels bigger (NEW YEAR, / NEW INCOME
      PLAN? / REAL ONLINE WORK: / YES); the EXCEPTION tag falls away whole behind the notice board (no fading ghost);
      the workers' laptop screens bigger. thumb_cut 0.67 chosen (scratch 129/thumbs.png: the film's own dark top band
      meets the dark board, no seam), thumb_t 0.1
- [x] final #2 (406 s render + 89 s captions, 43.23 s video, 1080x1920, 1297 frames): 33 frames of
      out/final_captions.mp4 checked (scratch 129/fin2a-b.png) + full-res crops (crops2.png): top text >= 7 % at rest,
      caption band empty, nothing readable right of 88 % / left of 5 % at rest, placeholders until spoken, figures land
      whole, no near-empty stretch of 1.5 s; edge check 0 issues; loop seam blurred mean diff 1.15/255, p99 4 (grain);
      mix -15.0 LUFS, TP -1.5 dBFS, no clipping, ducked music -31.5 LUFS
- [x] credits.md (hand-written, copied from scratch 129/credits.md AFTER final: final_steps' fetch_commons.py credits
      overwrites it)
- [x] film_spec.py -> pipeline/specs/129_online_income_ads.json, output/129_online_income_ads.mp4 (104 MB),
      output/129_online_income_ads_thumb.png (1.39 MB, 810x1440 after the tool's size cap, thumb_t 0.1, thumb_cut 0.67;
      read at 270x480: $10K A MONTH vs <$84 A MONTH). upload.build_body() dry run (nothing uploaded): description
      2,662 bytes, 11 tags
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav); out/final.mp4 +
      out/final_captions.mp4 kept

DONE 25 Dec 2026 (not uploaded, not scheduled, not committed: audio/takes and fonts/ are NOT in git yet).
To rebuild the sound or the film: final_steps.sh (= tools/film_build.sh final with make_score.py and
`mix_soundtrack.py --music audio/score.wav --music-db -4 --sfx-db -6 --duck-ratio 4 --duck-threshold 0.03
--music-eq-dip 4 --fade-in 0.02 --fade-out 0.02`), then copy credits.md back from scratch (or keep this one) and run
tools/film_spec.py. No shared tool changed.

## Notes
- Scratch: /tmp/claude-0/s/304593061043/scratchpad/129/ (make_script.py, make_meta.py, load.py, tools/ = review
  tools adapted from 127/128: edgecheck.py, frames.py, sheet.py, seam.py, audiocheck.py, mixcheck.py, thumbtest.py;
  vtest/ = the pronunciation pretests)
- Old spec 073 only read, never run as is (its localizations read by exec'ing the part before its json.dump, in
  memory). Do NOT upload / schedule / commit.
