# 149_degree_earnings_774: FINISHED (26 Dec 2026)

NEW topic (pillar earn_more, currency USD). Airs Sat 9 Jan 2027 22:30 IST (Sat 9 Jan, 12:00 pm ET).
Title: "Is College Worth It? Degree Holders Earn $774 More a Week" (57 chars; the working title). No related long film.
STATUS: FINISHED. Not uploaded, not scheduled, not committed (audio/takes, audio/*.json, fonts/ not in git yet).

## Research (26 Dec 2026; bls.gov / ed.gov / collegescorecard.ed.gov answer 403 to curl here -> web fetch tool + search)
- BLS "Usual Weekly Earnings of Wage and Salary Workers", USDL-26-0119, 28 Jan 2026 (2025 annual averages = 11-month
  averages: Oct 2025 not collected, shutdown). Text + Table 9 (read 3x, rows verbatim): full-time W&S workers 25+, median
  weekly: HS no college $966 (Q1 729, Q3 1,374); bachelor's and higher $1,740 (Q1 1,166, Q3 2,586); bachelor's only
  $1,578; advanced $1,918. Lead $1,740 vs $966 CONFIRMED. $774 x 52 = $40,248 asserted (spoken "about forty thousand").
- Added from the same table: top quarter of HS grads earn > $1,374; bottom quarter of bachelor's+ < $1,166.
- Georgetown CEW "Buyer Beware" (13 Oct 2020; upd. 19 Aug 2024): same major can vary $80,000 by college (NOT shown);
  supports "depends on major, school, debt"; built on College Scorecard data (earnings by field for each school).
  College Scorecard itself only confirmed via search results + CEW + Scorecard release notes (site blocked here).
- Photos: none in assets/photos fits; built without photos.

## Script (13 lines, 121 spoken words, 40.3 s): scratch 149/make_script.py -> script.json; beats 0 warnings
1 $774 a week: how much more college grads earn than high-school grads. / 2 That's the median for full-time workers,
in 2025. / 3 High-school grads, no college: $966 a week. / 4 A bachelor's degree or higher: $1,740. / 5 One card for
every dollar. This is the gap. / 6 Over a year, that's about $40,000. / 7 But that's a median. / 8 The top quarter of
high-school grads earn more than the bottom quarter of college grads. / 9 Some degrees pay back fast. Some barely do. /
10 It depends on the major, the school, and the debt. / 11 Before you borrow, look up earnings for that field at that
school. / 12 The government's College Scorecard lists them. / 13 So, is college worth it? (loops into 1)

## Look: THE CARD CATALOGUE AFTER HOURS
Dark walnut reading-room table from above under green banker's lamps; oak catalogue drawers pulled out with brass pulls,
cream catalogue cards typed (Special Elite) with red rule + rod hole, violet rubber stamps (Space Mono), red pencil
(Caveat), printed labels (Zilla Slab), a date-due slip, loan cards (labelled ILLUSTRATION), drawer fronts in brass frames.
TRUE SCALE: one card per dollar of weekly pay: a drawer of 966 cards beside 1,740 (buff guide tab every 100); crash zoom
(z 4.5) to single cards on "one card for every dollar"; the 774 extra cards light up; 52 stamps of $774 on the date-due
slip; line 8: red-pencil quartile lines on the same scale ($1,374 sits further along than $1,166).

## Progress
- [x] facts.py (asserts), script.json, voice test (scratch 149/vtest, medium.en: all numbers heard right)
- [x] voice v1: small.en all >= 0.93; small.en AND medium.en heard line 8 "out-earn" as "out-earned" -> re-worded to
      "earn more than", T03_catch re-voiced (--only), KEEP_TAKES=1 voice. VOICE FROZEN.
      voice_check.json (small.en) 1.00 x13 (lines 1-6, 11-13 from run 1, 7-10 from the re-voice, merged);
      voice_check_medium.json (medium.en, beam 5) 1.00 x13; words.json written.
- [x] fonts + LICENSES.txt, make_board.py (walnut, oak, fibre, ink), scene.py, probes of every line, strips of the moves,
      scratch 149/tools/check.py: 0 issues at rests (safe box 7-64.5 % / 5-88 %, overlaps)
- [x] make_score.py (felt piano, pad, bass, thud, reading-room tone), final_steps.sh, meta.json + credits.md
- [x] final #1: 24 + 20 frames + crops (scratch 149/fin1, fin1r): fixes: MEDIAN stamp off the card edge, Scorecard stamp
      tight under the last row
- [x] final #2 (1209 frames, render 503 s + captions 79 s): 24 frames + crops (scratch 149/fin2): clean. Longest
      near-empty 0.37 s (the whip into line 8); loop seam 1.66/255 (grain). Whole mix medium.en: word for word.
      Mix -14.9 LUFS, peak -1.8 dBFS; ducked music -30.8 LUFS.
- [x] film_spec.py -> pipeline/specs/149_degree_earnings_774.json, output/149_degree_earnings_774.mp4 (88 MB = captioned
      final), output/149_degree_earnings_774_thumb.png (1.36 MB, 810x1440; thumb_t 1.6, thumb_cut 1.0: 0.66 showed seams)
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav); out/final.mp4 + final_captions.mp4 kept
- After final #2, the age/year label strings moved into facts.py constants (identical text, asserted): no re-render needed.

To rebuild sound + film: films/149_degree_earnings_774/final_steps.sh, then tools/film_spec.py.
No shared tool changed.
Scratch: /tmp/claude-0/s/304593061043/scratchpad/149/ (make_script.py, make_meta.py, tools/, vtest/, dl/, fin1-2/)
