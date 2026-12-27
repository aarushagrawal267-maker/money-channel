# 161_google_pays_apple_20b: FINISHED (27 Dec 2026)

NEW topic (pillar business, currency USD). Airs Thu 14 Jan 2027 06:30 IST (Wed 13 Jan, 8:00 pm ET).
Brief: /tmp/claude-0/s/304593061043/scratchpad/brief161.txt. Scratch: /tmp/claude-0/s/304593061043/scratchpad/161/.
Not uploaded, not scheduled, not committed (audio/takes, audio/*.json, narration, fonts/ not in git yet: commit them
so the frozen voice survives a machine change).
Title: "Why Google Paid Apple $20 Billion in One Year" (45 characters; the working title). Related: youtube_1_65_billion
(also Google) is planned for 19 Jan 2027 06:30 IST, 5 days later (pipeline/queue.json).

## Research (27 Dec 2026): primary documents downloaded to scratch 161/src/
- Mem. Op. US v. Google, 1:20-cv-03010 (APM), D.D.C., Doc 1033, 5 Aug 2024 (courtlistener): FOF 299 "In 2022, Google's
  revenue share payment to Apple was an estimated $20 billion (worldwide queries)" (p.107); FOF 298 "Google pays Apple
  [redacted]% of its ad revenue on Safari and Chrome"; p.213 "Users ... rarely do. In 2020 only 5.1% of all search
  queries on iOS devices went to a rival GSE"; conclusion p.276: Section 2 violated "through its exclusive distribution
  agreements". CONFIRMED (lead 1 + lead 2).
- Final Judgment, Doc 1462, 5 Dec 2025 (justice.gov/atr/media/1421546/dl): IV.M Apple deals must expire after one
  year and let Apple promote rivals; payments not banned; 6-year term. CONFIRMED (lead 3).
- 36%: only in plaintiffs' proposed findings (Doc 839) citing Google's expert; redacted in the court's opinion: DROPPED.
- Google appealing: notice Jan 2026; brief 22 May 2026 "prevailed in the marketplace fair and square" (MacRumors;
  quoted in DOJ brief of 21 Oct 2026, "ORAL ARGUMENT NOT YET SCHEDULED", Nos. 26-5023/5047/5049).

## Look: THE EXCHANGE
A telephone switchboard at night, straight on: black Bakelite jack panel in cream-enamel frames, nickel jacks with
amber/white jewel lamps, ivory designation strips (League Gothic), red/tan cloth cords with plugs, chrome lever keys,
manila toll tickets with a violet stamp, neon nixie tubes for figures (Antonio Thin). The default IS a red cord from
SAFARI SEARCH BAR to GOOGLE. TRUE SCALE: $20 in tubes + BILLION; $634/s lands, then a tube meter counts at that rate
in real time; 1,000 lamps = 1,000 iPhone searches (2020): 949 amber, 51 white.

## Progress
- [x] research (facts.py, make_script.py -> script.json: 120 words, 14 lines, 5 takes; beats 0 warnings)
- [x] voice test (scratch 161/voicetest): "a rival" heard "arrival", "won" heard "one" -> re-worded ("rivals",
      "prevailed")
- [x] voice v1 (Chatterbox): small.en 1.00 x14; medium.en beam 5 (audio/voice_check_medium.json): 1.00 x13, line 6
      0.93 ("change the default" for "a default": article only). 40.30 s. VOICE FROZEN. words.json written.
- [x] fonts + fonts/LICENSES.txt; make_board.py (panel, ivory, mesh, lamps, shadows); scene.py
- [x] probes p1-p3 + strips1 (scratch 161/): fixed route layout (labels above jacks, U cord), spacing between
      clusters (margins tool scratch 161/tools/margins.py: clean), running meter format, lesson simplified
- [x] make_score.py (D minor bass, FM bell, relays, hum, nixie ignitions), final_steps.sh
- [x] make_meta.py -> meta.json (45-char title; description 3,272 bytes; es pt hi id de fr), credits.md, photos.json
- [x] final #1 (1209 frames, render 341 s + captions 78 s): 26 frames (scratch 161/fin1_*.jpg): the court's
      blacked-out sentence showed only ~0.5 s -> REVENUE SHARE, the line and the slip now come in from L(4)+0.1.
      Mix -15.0 LUFS, peak -2.1 dBFS, music stem -34.7 LUFS. Whole mix medium.en beam 5: 0.995 ("the default").
      Description: added the government's cross-appeal (payment ban), from the DOJ brief of 21 Oct 2026.
- [x] final #2: 27 frames (scratch 161/fin2_*.jpg) + crops (crops2.jpg): clean except line 11's two rules showed
      ~0.5 s before the whip -> rule 1 on 'go', rule 2 on 'exclusive', camera holds B3 to E(11)+0.3 (strip checked).
      Loop seam 3.2/255 mean (grain only).
- [x] final #3 (1209 frames, render 344 s + captions 63 s): 26 frames (scratch 161/fin3_*.jpg) + crops: clean
      (only 0.2 s label fade-ins in passing). Loop seam 3.3/255 mean (grain only); mix -15.0 LUFS, peak -2.1 dBFS,
      music stem -34.7 LUFS; 40.3 s (captioned file 40.17 s, ends inside the 0.6 s hold = frame 0).
- [x] film_spec.py -> pipeline/specs/161_google_pays_apple_20b.json, output/161_google_pays_apple_20b.mp4
      (= out/final_captions.mp4, 102 MB), output/161_google_pays_apple_20b_thumb.png (1.37 MB, 810x1440; thumb_t 0.0 =
      the hook frame, thumb_cut 1.0; recentred 0.655 / 0.62 tried in scratch 161/thumbtest: visible seams, not used)
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav); out/final.mp4 + final_captions.mp4 kept

To rebuild sound + film: films/161_google_pays_apple_20b/final_steps.sh, then tools/film_spec.py.
No shared tool changed (audio/medium_check.py is a copy of films/123_start_early/audio/medium_check.py).
Check: "APPEAL PENDING AS OF DEC 2026" (no D.C. Circuit decision found; DOJ brief of 21 Oct 2026 says oral argument
not yet scheduled): re-check before 14 Jan 2027.
