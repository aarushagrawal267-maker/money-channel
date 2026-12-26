# 141_marvel_bankrupt_to_4b: FINISHED (26 Dec 2026)

STATUS: FINISHED. Not uploaded, not scheduled, not committed (audio/takes, audio/*.json, fonts/ not in git yet).

NEW topic (pillar case_study, currency USD). Airs Thu 7 Jan 2027 06:30 IST (Wed 6 Jan, 8:00 pm ET).
Title (working title kept): "Did Marvel Go Bankrupt? Then Disney Paid $4 Billion".

## Research (26 Dec 2026, scratch 141/dl, curl / sec.gov EDGAR, HTTP 200)
- Disney press release 31 Aug 2009: ~$4 billion, $30 cash + ~0.745 Disney shares, $50/share, 5,000+ characters. CONFIRMED.
- Disney 10-K FY2010 (filed 24 Nov 2010): completed 31 Dec 2009, purchase price $4.2 billion (description only).
- Chapter 11 on 27 Dec 1996: Comichron + Marvel Entertainment Group 10-K/A 1997 (filed 30 Apr 1998) + Marvel
  Enterprises 10-K 2001. CONFIRMED. Fleer/SkyBox among the debtors; comic and card markets shrinking (10-K/A).
- $525M non-recourse facility, Merrill Lynch, film rights to ten characters: Slate 2012 + Marvel 8-Ks 28 Apr / 6 Sep
  2005. CONFIRMED. Said "2005" only (month and 7- vs 8-year term differ between sources).
- Iron Man + Hulk added Oct 2006 (8-K 4 Oct 2006, "not included in the initial" facility); Iron Man released 2 May 2008
  (10-K 2008).
- Dropped/changed: Slate's $62M Spider-Man figure (single secondary source), Fleer/SkyBox prices (Comichron only),
  "toys" (lead) -> trading-card makers only; "took a loan" -> "lined up a loan".

## Progress
- [x] facts.py (asserts; every on-screen string pinned), script.json (scratch 141/make_script.py + fact_notes.json),
      beats lint 0 warnings
- [x] pronunciation test (scratch 141/vtest, medium.en beam 5): all 6 hard lines heard right
- [x] fonts/: burst (Bangers), letter/letterm (Shantell Sans 800/600), noteb/notex (Roboto Condensed 700/800); LICENSES.txt
- [x] voice (Chatterbox, first build, 40.32 s, speech 35.1 s): small.en >= 0.90 all 11 lines (line 4 heard 'vented');
      medium.en beam 5 (audio/medium_check.py -> voice_check_medium.json): 1.00 on 10 lines, 0.96 line 2 (only '1990s'
      digits vs 'nineteen nineties'), line 4 heard 'rented'; every number heard right. words.json written. FROZEN.
- [x] make_board.py (table, bristol, dots, inkwear), scene.py, probes (every line, 6 rounds), strips (A->B, C->D whip,
      wide -> A), edge check 0 issues, glyph check none missing
- [x] make_score.py (D minor caper combo), final_steps.sh (music -3 dB), meta.json + credits.md (scratch 141/make_meta.py)
- [x] final #1, #2, #3 (1209 frames delivered, 40.3 s, 1080x1920; render ~410 s + captions ~80 s each). Reviewed 23 + 22
      + 20 frames of out/final_captions.mp4 (scratch 141/fin1*, fin2*, fin3*), full-res crops (crops1.png top/caption
      band, crops2.png small type). Every number re-read against facts.py. Loop seam mean 0.96/255, p99 3.0 (grain only);
      near-empty scan: no run (lowest 5.1 mid-whip at 26.25 s); mix -15.0 LUFS, music stem -32.2 LUFS; whole mix
      (medium.en beam 5) word for word. Fixes after #1: ratio line and lesson note earlier, E2 hold longer; after #2:
      paper clip off the N of IRON MAN.
- [x] film_spec.py -> pipeline/specs/141_marvel_bankrupt_to_4b.json, output/141_marvel_bankrupt_to_4b.mp4 (81 MB, = the
      captioned final), output/141_marvel_bankrupt_to_4b_thumb.png (1.39 MB, 810x1440; thumb_t 2.0 = the splash page,
      thumb_cut 1.0: 0.655 showed seams top and bottom)
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav); out/final.mp4 + final_captions.mp4 kept

## Script (11 lines, 123 spoken words, one take per line)
1 $4 billion: Disney's price for Marvel in 2009. / 2 Rewind to the 1990s. Marvel piled up debt buying trading-card
makers. / 3 Then sales slumped. In 1996, it filed for bankruptcy. / 4 Its heroes were rented to other studios, for a small
cut. / 5 In 2005, it lined up a $525 million loan to make its own films. / 6 The collateral: film rights to ten characters.
/ 7 If films flopped, lenders could take those rights, not the company. / 8 Iron Man was added later, hitting theaters in
2008. / 9 The next year, Disney agreed to buy Marvel and its 5,000-plus characters. / 10 Lesson: own your best asset.
Don't rent it out cheap. / 11 That's how a bankrupt company ended up worth... (loops into 1)

To rebuild sound + film: films/141_marvel_bankrupt_to_4b/final_steps.sh, then tools/film_spec.py. No shared tool changed.

## Look: THE INKING TABLE
A comic artist's drafting table at night: six 11x17 Bristol art boards (non-photo-blue rulings, ruler ticks, crop marks)
on black-stained pine under a swing-arm lamp, ink pots, brush jar, steel rule. Every cluster is a comic page: panels sit
as blue pencil roughs until the narrator reaches them, then ink on and colour in (four-colour Ben-Day dots), yellow
narration boxes, starbursts, burst lettering, manila tags, a rubber stamp, a ticket stub. No logo or character drawn.
TRUE SCALE: 1 Ben-Day dot = $1 million (525 red loan dots, then the panel fills to 4,000 = ~$4 billion, ~7.6x the loan);
1 printed square = 1 character (5,000, the ten pledged lit and named).

## Layout (scene.py)
Columns XL/XR = -2300/+2300; art boards 3400 x 5250, rows R0/R1/R2 = 0/6750/13500. A hook (XL,R0) -> B 1990s/bankrupt
(XL,R1) -> C licensed/loan (XL,R2) -> whip -> D collateral (XR,R2) -> E Iron Man/Disney (XR,R1) -> F lesson (XR,R0) ->
wide over the table -> A = the frame-0 key (last 0.6 s held frame by frame). Top tiers framed top-anchored (z 0.86),
bottom-tier lines framed as the whole page (z 0.70) so nothing is cut at the top edge; camera keys arrive-and-hold
(same x, y) so the monotone spline rests instead of drifting.

## Notes
- Scratch: /tmp/claude-0/s/304593061043/scratchpad/141/
- Do NOT upload / schedule / commit.
