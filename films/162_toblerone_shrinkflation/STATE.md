# 162_toblerone_shrinkflation: FINISHED (27 Dec 2026)

NEW topic (pillar financing_traps, currency USD; story in GBP, UK only). Airs Thu 14 Jan 2027 18:30 IST (8:00 am ET).
Brief: /tmp/claude-0/s/304593061043/scratchpad/brief162.txt. Scratch: /tmp/claude-0/s/304593061043/scratchpad/162/.
Not uploaded, not scheduled, not committed (audio/takes, audio/*.json, narration, fonts/ not in git yet: commit them
so the frozen voice survives a machine change).
Title: "What Is Shrinkflation? Toblerone Cut 10% and Kept the Box" (57 characters; the working title).

## Research (27 Dec 2026) -- details and quotes in facts.py
- 400g -> 360g, 170g -> 150g, wider gaps, higher ingredient costs, UK only: ITV News 8 Nov 2016 (ITV refused this
  machine; read in the STV News archive copy), Fortune 8 Nov 2016, Irish Times 8 Nov 2016 ("keeping the price and the
  packaging the same"), ESM/Bloomberg 8 Nov 2016. CONFIRMED.
- back to the original shape at 200g: ITV 21 Jul 2018 (STV copy), ConfectioneryNews 31 Jul 2018. CONFIRMED.
- 150g = GBP 1, 200g expected GBP 2.50 (GBP 2 promo): The Grocer Jul 2018 (captcha here; confirmed via two standard
  web searches of the article) + GBP 1 independently (Guardian via Confectionery Production 24 Jul 2018, "around
  £1"; Guardian RRP GBP 3.09 -> description only). Labelled EXPECTED.
- per 100 g 66.7p -> GBP 1.25 = +87.5%: asserted in facts.py.

## Look: THE AISLE AFTER HOURS
A supermarket chocolate shelf at night, straight on: blue-grey steel gondola back panels between slotted uprights,
white steel shelf lips over dark ticket channels, e-paper shelf labels (black/red e-ink, figures land with an e-ink
refresh flash and an LED blink), a red shelf wobbler (-10%), hanging header cards, a red scanner line, a thermal
receipt, coins, one cold fluorescent tube per bay. Fonts: Red Hat Display (sign/fig), Fira Sans Condensed (lab/labb/
note), Share Tech Mono (rcpt). Not used before (no supermarket shelf / e-paper label world in films/*/STATE.md).

## Progress
- [x] research, facts.py, make_script.py -> script.json (124 words, 14 lines, 4 takes)
- [x] voice tests (scratch 162/voicetest, voicetest2): Mondelez heard "Mondalese"/"Mondelez" depending on seed (kept
      the real spelling; the build retries); "an expected" heard "and expected" -> "was expected at"
- [x] voice v1 (Chatterbox): small.en 1.00 x12, line 3 0.90 / line 7 0.80 ("Mondalese"/"Mondalaz": Whisper's spelling
      of the name); medium.en beam 5 (audio/voice_check_medium.json): 1.00 x13 incl. both "Mondelez" lines, line 9
      0.90 (£ formatting only). 41.72 s. VOICE FROZEN. words.json written. Beats lint 0 warnings (typed phrases that
      repeated the spoken line re-worded: FANS UNCONVINCED, THE PRICE RISE YOU DON'T SEE, UNIT PRICE: THE ONE TO
      COMPARE, IGNORE BOX SIZE AND STICKER PRICE).
- [x] fonts + fonts/LICENSES.txt; make_board.py (steel, epaper, card, shadows); scene.py
- [x] probes p1-p4 + strips1 (scratch 162/), margin tool scratch 162/tools/margins.py: clean (GAP 2000 between
      clusters; heading of A3 and the B2 labels fade when the camera leaves them)
- [x] make_score.py (A minor plucks, sine bass, tube buzz, chiller; e-paper ticks, scanner beeps, coin clinks,
      receipt printer), final_steps.sh, make_meta.py -> meta.json (57-char title, 3,102-byte description), credits.md,
      photos.json (no photos)
- [x] final #1 (1252 frames, render 277 s + captions ~65 s): 24 frames (scratch 162/fin1_*.jpg) + crops (crops1.jpg):
      clean. Mix -15.0 LUFS, peak -1.4 dBFS, music stem -36.1 LUFS. Loop seam 3.7/255 mean (grain only; wobbler
      crops identical). Changed: "UK · NOV 2016" -> "UK · REPORTED 8 NOV 2016" and the tag -> "TOBLERONE · UK · 2016"
      (the change was reported on 8 Nov 2016; Mondelez's statement was issued in October), the loop whip now starts on
      'pay' (shorter blur).
- [x] final #2 (1252 frames, render 244 s + captions 63 s): 36 frames (scratch 162/fin2_*.jpg) + crops (crops2.jpg):
      clean. Mix -15.0 LUFS, peak -1.4 dBFS, music stem -36.1 LUFS. 41.72 s (captioned file 41.70 s; last frame =
      frame 0). Every on-screen number is a facts.py constant (audited: 1.00, 1.25, 10, 100, 150, 170, 2.50, 20,
      200, 2016, 2018, 360, 40, 400, 66.7, 67, 8, 87.5; coin faces £1 / 50p).
- [x] film_spec.py -> pipeline/specs/162_toblerone_shrinkflation.json, output/162_toblerone_shrinkflation.mp4
      (= out/final_captions.mp4, 104 MB), output/162_toblerone_shrinkflation_thumb.png (1.62 MB, 810x1440; thumb_t 0.0
      = the hook frame, thumb_cut 1.0; recentred 0.64 / 0.60 tried in scratch 162/thumbtest: black bands / cut wobbler,
      not used)
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav); out/final.mp4 + final_captions.mp4 kept

To rebuild sound + film: films/162_toblerone_shrinkflation/final_steps.sh, then tools/film_spec.py.
No shared tool changed (audio/medium_check.py is a copy of films/123_start_early/audio/medium_check.py via 161).
Check: The Grocer page (captcha here) was confirmed only through web-search summaries; the GBP 1 is independently
confirmed (Guardian via Confectionery Production). The Guardian's RRP was GBP 3.09 (the description says so).
