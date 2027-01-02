# 189_ticket_fees_27_percent: FINISHED (2 Jan 2027 UTC)

NEW topic (pillar financing_traps, currency USD). Airs Sat 23 Jan 2027 22:30 IST (Sat 23 Jan, 12:00 pm ET).
Brief: /tmp/claude-0/s/304593061043/scratchpad/brief189.txt. Scratch: /tmp/claude-0/s/304593061043/scratchpad/189/
Not uploaded, not scheduled, not committed.
Title: "Why Are Ticket Fees So High? A GAO Study Found 27%" (50 characters). The working title's "Concert" and "27% on
Average" were changed: GAO's 27% covers concert, theater and sporting events (concerts and theater were ~30%), and it
is a 2018 sample, not today's fee.

## Research (2 Jan 2027): see facts.py docstring
- GAO-18-347 PDF read with pdftotext (Highlights, pp. 1, 15-17, 23, 28): 27% / 31% / "sometimes in excess of 40
  percent" / fees shown only after payment info (3 of 11 resale sites) / venues' exclusive contracts, fee sharing.
- FTC press release May 5, 2025; Federal Register 90 FR 2066 (Jan 10, 2025, effective May 12, 2025); eCFR Part 464
  text (up to date as of Dec 30, 2026, single version). Status: in force, unamended, enforced (FTC, Apr 9, 2026);
  TICKET Act passed the House Apr 29, 2025, never enacted (congress.gov API); no court challenge found.

## Progress
- [x] facts.py (asserts), make_script.py -> script.json (123 words, 11 lines, 6 takes), beats lint 0 warnings
- [x] fonts: Anton (poster), Alfa Slab One (wood), Barlow Condensed 500/600/700 (snipem/snipe/snipeb), all OFL
- [x] voice (Chatterbox): small.en 1.00 on all 11 lines. medium.en beam 5: line 1 first heard "average" for
      "averaged" (present tense!) -> line 1 re-worded "Ticket fees were 27% of the ticket's price, on average." and
      T01 re-voiced: 1.00; line 2 0.90 ("U.S." formatting); lines 3-11 1.00; all figures heard right. 39.1 s.
      VOICE FROZEN. word_times.py -> audio/words.json
- [x] make_board.py textures (the fly-posted wall: brick under torn, faded, letterless old posters; paper, wrinkle,
      ink voids)
- [x] scene.py (THE FLY-POSTED WALL IN LATE SUN); probes p1-p4 + strips of every move (scratch 189/): fixed the
      WHO GETS THE FEES? snipe (echoed line 6: removed), the FTC snipe covering the date, the seller icon over SELLER,
      rows cut at the F9/F10 frame edges (date and fine print leave), the circle over TOTAL, the empty lower frame on
      line 8 (an old FROM $100 / + FEES AT CHECKOUT listing is now pasted over by the rule's TOTAL $127), zooms
      (A2 0.79, B 0.95, C 0.83, D 0.89, E/F 0.95), a beat in line 1 (pink underline)
- [x] rule-5 check (scratch 189/tools/rule5.py, rule4.py logic at 1080x1920, a sheet's rows joined): 0 echoes;
      by eye: ALL-IN / AT CHECKOUT replaced by TOTAL VS. TOTAL (too close to "all-in price at checkout")
- [x] make_score.py (a soundcheck through the wall, E minor -> G major at the lesson; paste swish + wet slap per
      sheet, felt-tip squeak per mark, alley traffic), final_steps.sh; mix -15.0 LUFS, music stem -32.8 LUFS
      (music-db then raised 1.5 dB), noise_scan 0/156 on the mix
- [x] make_meta.py -> meta.json + credits.md (title 50 chars, description 2.6 KB, 6 localisations <= 57), fonts/LICENSES
- [x] final #1 (455 s render, 1173 frames, 39.10 s): 21 frames reviewed (scratch 189/fin1_a.jpg, fin1_b.jpg) + crops.
      Found: the FTC note running off both sides (3% / 91%; now 3 rows), the C source note readable only 0.2 s (now
      pasted with CARD NUMBER; C holds to line 6). Added an automated margin check (scratch 189/tools/margins.py:
      text >= 5% left, <= 88% right, >= 7% top, never straddling the caption band, while the camera rests): clean
      (only the moving glide home touches the edges)
- [x] final #2 (486 s render, 1173 frames, 39.10 s, 1080x1920, 30 fps): 27 frames (scratch 189/fin2_a.jpg,
      fin2_b.jpg) + full-res crops (crop2.jpg): clean. noise_scan 0/155 (output mp4 = final_captions.mp4); loop seam
      3.0/255 mean (grain); mix -15.0 LUFS, music stem -31.3 LUFS; rule 5: 0 echoes; every on-screen figure from
      facts.py (asserted): ??% -> 27%, 31%, 40%+, GAO "SOMETIMES IN EXCESS OF 40 PERCENT", DATA 2017-18, GAO 2018,
      3 OF 11 (p. 23), p. 15, EXAMPLE $100 / +27% / $127 (stub = 27% of the ticket), $100 + FEES $27, MAY 12, 2025,
      16 CFR 464
- [x] make_meta.py 3.0 1.0; film_spec.py -> pipeline/specs/189_ticket_fees_27_percent.json, output/189_ticket_fees_27_percent.mp4
      (77.0 MB, = the captioned final), output/189_ticket_fees_27_percent_thumb.png (810x1440, 1.55 MB; thumb_t 3.0:
      the question, 27%, ON TOP OF THE PRICE, the pink underline; thumb_cut 1.0)
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav, audio/sfx_base.wav); out/final.mp4
      + final_captions.mp4 kept

To rebuild sound + film: films/189_ticket_fees_27_percent/final_steps.sh, then python3 make_meta.py 3.0 1.0 and
tools/film_spec.py. audio/medium_check.py is a copy of 188's. audio/voice_check.json holds lines 1-2 only (the T01
re-voice); small.en 1.00 for lines 3-11 is in audio/chatterbox.log. No shared tool was changed. Commit audio/takes,
audio/*.json, narration and fonts/ so the frozen voice survives (not done: the brief says no commits).

## Look: THE FLY-POSTED WALL IN LATE SUN
The sooty brick wall of an alley beside a music venue, seen straight on in low late-afternoon sun, thick with old
wheat-pasted gig posters faded to pastel and torn back to the brick (no letters, no bands, no logos). The story is
pasted on as fresh posters: cream newsprint screen-printed in black wood type, the fees in fluorescent pink; snipes
(narrow strips) carry the labels and sources; a black cast-iron downpipe runs between the two columns. TRUE SCALE:
every ticket = 100% of its price, and each pink fee stub pasted on its end is the fee's share of it (27%, 31%, 40%+);
the EXAMPLE ticket is $100 long and its pink stub $27.
