# 114_payday_loans: state (resume from here)

Remake of 069_payday_loans ("Payday Loan APR: Why a $15 Fee Is 391%"). Pillar financing_traps (money traps), USD,
global viewer. Airs Tue 29 Dec 2026 06:30 IST (Mon 8 PM ET). No new research: facts.py copies the old spec's
constants, source comments and asserts; every on-screen string is pinned there.

## Look: THE TIME-CLOCK WALL
The steel wall of a factory's clocking-in station under a cold tube light (make_board.py: blue-grey HAMMERTONE enamel,
round hammered dimples (Worley cells) with metallic flakes, one panel seam with pan-head screws down the gap between
the columns). On it: manila TIME CARDS (one card = one two-week round of the loan) printed in sepia (Oswald), the
time clock's dot-matrix IMPRINTS on them (Doto round dots: violet = amounts and days, red = fees, green = credit
union), black steel card-rack POCKETS, a cream TIME CLOCK that punches each new fee, embossed DYMO tape labels
(black / red / green), stencilled wall PAINT (Saira Stencil One, cream and red) for the big figures, rubber stamps
(STILL OWED red, NO ROLLOVERS green). The fees stack as $60 cards in a rack against the $400 loan card (to scale:
one pocket = $60, the loan 6.67 pockets tall, a red dashed line at its top). Not used before: no steel / hammertone
wall, no time cards, time clock or Dymo tape in any film. No photos (everything drawn).

## Script (12 lines, 124 spoken words, one line per take, 41.1 s) -- see script.json
1 A $15 payday fee can be a 391% APR. / 2 The CFPB says the typical fee is $15 per $100, for two weeks. / 3 Over a
year, that's 391%. / 4 But four out of five get rolled over or renewed. / 5 Each rollover means a new fee. / 6 Say you
borrow $400: that's $60 every two weeks. / 7 After seven rounds, $420 in fees. / 8 And you still owe the $400. /
9 CFPB data: one loan plus six renewals costs more in fees than the loan. / 10 Instead, ask a credit union about a
payday alternative loan. / 11 A federal credit union can't roll one over. / 12 Fees vary by state. Before you sign,
turn the fee into an APR, because (loops into line 1)

## Progress
- [x] facts.py (old asserts + checks of every string shown), script.json (+ fact_notes, heroes synced with the
      scene), fonts/ + LICENSES.txt, photos.json (no photos; illustrations listed)
- [x] make_board.py (steel.png hammertone, manila.png, mint.png)
- [x] voice (Chatterbox, 21 Dec). Round 1: small.en 1.00 on 11 lines; line 4 "four in five" heard "four and five"
      by small.en AND medium.en -> "four out of five" (the CFPB's own words); line 10 "Safer:" heard as a question ->
      "Instead, ask a credit union ...". Re-voiced T04 + T10 with --only, then KEEP_TAKES=1 voice. Final: 12/12 lines
      1.00 (audio/voice_check.json, both rounds merged); medium.en beam 5 (audio/medium_check.py ->
      audio/voice_check_medium.json): every line, number and acronym (CFPB, APR) heard right. The whole final mix
      transcribes word for word (small.en beam 5).
- [x] word_times.py -> audio/words.json (line 12 "fee" is nth=1: nth 0 matches "Fees")
- [x] scene.py; 3 rounds of probes (one still per line) + strips of all 10 camera moves. Fixes: line-2 push onto the
      card cut the 391% at the caption band -> line 2 keeps the whole of A in frame (light on the card); BORROWED ran
      into $100 (card 3000 wide, imprints at +1250); PALs collided with a band label (removed; FEDERAL CREDIT UNIONS
      moved to the NCUA line); example placeholders showed during line 5 (q_from = line 6); ROLLOVER pocket fades in
      on line 11; line 5 frames the clock alone (zoom 1.15); line 10 frames the card only; dashed loan line moved
      behind the cards (it struck through ROUND 7); wall contrast lowered.
- [x] final render #1 (260 s): 28 frames + crops checked. Fixed: the running total rode on top of the stack and a
      falling card passed over it -> a fixed counter above the rack, swapped in place on each card's landing
      ($60 ... $360 cream, $420 red; hidden only while the 7th card falls through it); $105 ring narrowed.
- [x] final render #2 (249 s): 38 frames + close crops of out/final_captions.mp4 checked (top text >= 8.5 % at rest,
      nothing right of 88 % or left of 5 %, caption band 72-86 % empty, no colliding labels, placeholders until
      spoken, counter steps only $60 at a time). Loop seam: blurred mean diff 1.06/255, p99 4 (grain only).
- [x] meta.json (title 38 chars = the old title, description 2,067 bytes, 12 tags, 6 localizations <= 54 chars,
      thumb_t 0.5, thumb_cut 1.0: the re-centring would paste the hook onto a smooth board, a seam on hammertone)
- [x] film_spec.py -> pipeline/specs/114_payday_loans.json, output/114_payday_loans.mp4 (87.9 MB),
      output/114_payday_loans_thumb.png (1.73 MB, 810x1440, looked at: card + 391% APR read on a phone)
- [x] credits.md (no photos; drawn items, fonts, voice)
- [x] intermediates deleted (out/chunks, out/burn, out/probe); out/final.mp4 + out/final_captions.mp4 kept

DONE 21 Dec 2026 (not uploaded, not scheduled, not committed).

## Layout (scene.py)
Left column XL=-2300: A hook (0..4590: PAYDAY LOAN card, 391% APR, CFPB quote), C one year (5740..10365: 26 cards of
15% + sliver, formula, 391%), D 4 out of 5 (11515..14509: five cards in pockets, ROLLED OVER).
Right column XR=2300: H the check (0..2805), G credit union (3955..8210: PALs card, ROLLOVER pocket + stamp),
F per $100 (9360..14013: 1 loan + 6 renewals card, $105 ringed), E the example (15163..22777: the clock + ROUND 2
card, EXAMPLE $400 × 15% = $60, the loan card and the 7-pocket rack, counter, 7 ROUNDS = 14 WEEKS).
Camera: A (lines 1-2) -> C -> D -> E clock (5) -> E example (6) -> E rack (6 end - 8) -> F -> G (card, then all) ->
H -> whip left onto the frame-0 key of A (the last 0.6 s hold it frame by frame; line-2 imprints and the CFPB Dymo
fade during the whip).

## Notes
- Scratch: /tmp/claude-0/-home-user/c283dfc0-975e-58fb-a197-58d88a110d6f/scratchpad/114/
- Do NOT upload / schedule / commit (caller does it). pipeline/remake_queue.json status not touched.
- Old spec pipeline/specs/069_payday_loans.py was only read, never run.
