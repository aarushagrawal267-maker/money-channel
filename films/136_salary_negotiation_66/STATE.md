# 136_salary_negotiation_66: FINISHED (26 Dec 2026)

STATUS: FINISHED. Not uploaded, not scheduled, not committed (audio/takes, audio/*.json, fonts/ not in git yet).

NEW topic (pillar earn_more, currency usd). Airs Tue 5 Jan 2027 18:30 IST (8:00 am ET).
Title (kept the working title, 51 chars): "Should You Negotiate Salary? 66% Who Asked Got More".

## Research (26 Dec 2026)
- Pew short read (Kim Parker, 5 Apr 2023) downloaded with curl (HTTP 200) -> scratch 136/dl/shortread.txt.
  Confirms 28% / 38% / 35% among those who asked; men 32% vs women 28% asked; 39% satisfied / 38% not comfortable.
- Pew topline PDF (www.pewresearch.org/wp-content/uploads/2023/04/sr_2023.04.04_salaryneg_topline.pdf; the lead's
  legacy. host fails TLS here) -> scratch 136/dl/topline.txt. ATP Wave 121, Feb 6-12 2023. JOBNEG1 (n=5,188):
  30% asked, 60% did not, 10% don't remember. JOBNEG2 (n=1,673): 28 / 38 / 35 (sum 101, rounding).
- Leads: all three confirmed. 66% = 28 + 38 (own sum of the published rounded shares). $3,000 x (1.03^30-1)/0.03 =
  $142,726 (own illustration, shown as about $143,000 with the year-by-year sum on screen). "Never asked" worded as
  "didn't ask" (the question is about the last hire).

## Look: THE NIGHT BRICKYARD
A bricklayer's site after dark: an old red-brick back wall, galvanised scaffold tubes framing six bays, a halogen work
lamp over each, plywood site boards, concrete footings, pallets and piers of new bricks; type is stencil-spray site
marking (Big Shoulders Stencil) and Barlow Condensed. Bricks are the unit of every count: hook = a pier of 66 bricks
(28 yellow + 38 amber, 1 brick = 1% of those who asked); a pallet of 100 bricks painted 60 grey NO / 30 yellow YES /
10 pale; piers of 28 and 38 merge brick by brick into one of 66, a grey pier of 35; the payoff at TRUE SCALE: 30 piers,
1 brick = $100 of extra pay, 30 bricks in year 1 to 70.7 in year 30, 1,427 bricks in all; the lesson as a footing
FIRST SALARY with courses chalked x1.03; a plywood checklist ASK ONCE / POLITELY / MARKET NUMBER.

## Script (13 lines, 124 spoken words, one take per line) -- script.json (scratch 136/make_script.py)
1 66% of U.S. workers who asked for more pay got more. / 2 Yet 6 out of 10 didn't ask. / 3 Pew Research asked: when
you were last hired, did you ask for more pay? / 4 60% said no. 30% said yes. / 5 Of those who asked, 28% got what
they asked for. / 6 Another 38% got more, just not all of it. / 7 That's 66% who came out ahead. / 8 35% got just the
first offer. / 9 Why it matters: say asking adds $3,000 to your starting pay. / 10 With 3% raises for 30 years, /
11 that's about $143,000 more, before tax. / 12 Your first salary is the base every raise multiplies. / 13 So ask once,
politely, with a market number, because... (loops into 1)

## Progress
- [x] research, facts.py (asserts), script.json (+ fact_notes), beats lint 0 warnings
- [x] pronunciation test (scratch 136/vtest, medium.en beam 5): "U.S. workers", "Pew Research", 66/60/30/28/38/35%,
      "one hundred forty-three thousand dollars" all heard right.
- [x] voice (Chatterbox, 26 Dec): small.en 1.00 on 12 lines (line 1 0.90 = "U.S." heard "US"). medium.en beam 5
      (audio/medium_check.py -> voice_check_medium.json): line 2 "six in ten" heard "6 and 10" (0.89) -> reworded
      "Yet six out of ten didn't ask.", re-voiced --only T02_yet (1.00), KEEP_TAKES=1 rebuild; now 1.00 on all 13.
      41.58 s. Voice FROZEN. word_times.py -> audio/words.json. split_takes: 0 flagged.
- [x] fonts/ + LICENSES.txt: fig = Big Shoulders Stencil Display Black (static instance of the variable font),
      head/noteb/note = Barlow Condensed Black/Bold/SemiBold, stencil = Saira Stencil One (all OFL), cond/hand get_fonts
- [x] make_board.py (wall, plywood, concrete, brick + header sprites), scene.py, no photos (photos.json empty)
- [x] probes (4 rounds, one per line + every 1 s) + strips (A->B, merge, C->D, D pull-back, D->E, E->F, F->wide->A);
      edge check (scratch 136/tools/edgecheck.py) 0 issues at rest; glyph check none missing (Barlow has no superscript
      zero: the arithmetic line is the year-by-year sum $3,000 + $3,090 + ... + $7,070 = $142,726).
- [x] make_score.py (A minor pad, soft bass pulse, marimba notes, C major + rising arpeggio under the payoff, night-yard
      bed), final_steps.sh
- [x] meta.json + credits.md (scratch 136/make_meta.py); description 2,023 bytes; translations es pt hi id de fr <= 60
- [x] finals #1-#3 reviewed (scratch 136/fin1a-b, fin2a-b, fin3 + crops): fixed the empty right of cluster C after the
      merge (chalked column sum), sooted wall bricks reading as black bars at zoom 2, YET 60% DIDN'T ASK breaking the
      loop seam (now leaves in the final wide), the arithmetic line showing only 0.5 s, "5,188 US" -> "U.S.".
- [x] final #4 (1247 frames, 41.57 s, 1080x1920): 20 frames of out/final_captions.mp4 (scratch 136/fin4.png) + full-res
      crops (crops4.png): all type below 7 % at rest, caption band plain wall; edge check 0; near-empty scan: no run;
      loop seam mean 1.30/255, p99 4.0 (grain only). Mix -15.0 LUFS, -1.5 dBTP, ducked music -29.5 LUFS; whole mix
      medium.en word for word (only number formatting).
- [x] film_spec.py -> pipeline/specs/136_salary_negotiation_66.json, output/136_salary_negotiation_66.mp4 (111 MB),
      output/136_salary_negotiation_66_thumb.png (1.74 MB, 810x1440; thumb_t 0.1, thumb_cut 1.0 = the hook frame as is).
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav); out/final.mp4 + final_captions.mp4 kept

To rebuild sound + film: films/136_salary_negotiation_66/final_steps.sh, then tools/film_spec.py. No shared tool changed.

## Notes
- Scratch: /tmp/claude-0/s/304593061043/scratchpad/136/
- Do NOT upload / schedule / commit.
