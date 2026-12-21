# 117_mortgage_prepay: state (resume from here)

Remake of 048_mortgage_prepay ("One Extra Mortgage Payment a Year: $143K Saved?"). Pillar money_math, USD, US-centred,
global viewer. Airs Wed 30 Dec 2026 06:30 IST (Tue 8 PM ET). No new research: facts.py copies the old spec's rate
(Freddie Mac PMMS 7.28% as of Nov 19, 2026), source comment, example loan, amortisation code and asserts; every
on-screen string is pinned there.

## Look: THE STAIRWELL WALL
A tall unfinished wall of fresh drywall in a house being built, under one work light (make_board.py: gypsum sheets
8 x 4 ft hung sideways with staggered joints, seams taped and mudded and sanded, screw dabs along studs 16 in apart,
faint pencil marks and a blue chalk line, all at the tape's scale of 450 world px a foot). A 30-ft tape measure is
hooked over a screw at the top and hangs down the wall: the loan's term, 1 ft = 1 year, 1 inch = 1 monthly payment.
On "Paid off" its case reels up the blade from 30' to 23' 9" and a dashed pencil outline keeps the old end. Money is
torn strips of painter's tape to scale (blue borrowed, red interest; the red one is torn at $442K and the $143K piece
peels off). Headings and numbers are sprayed through a stencil (Stick No Bills; black, green = saved, red =
interest), notes in carpenter's pencil (Patrick Hand), marker on tape (Mansalva). One photo print taped up (P01).
Not used before: no wall / drywall / tape-measure world in any film (checked films/*/STATE.md).

## Script (12 lines, 125 spoken words, one line per take, 42.5 s) -- see script.json
1 One extra mortgage payment a year can save about $143,000. / 2 Say you borrow $400,000 for 30 years, / 3 at 7.28%,
the US average in late November. / 4 That's $2,737 a month. / 5 Interest alone: about $585,000. More than you
borrowed. / 6 Now pay 13 times a year, not 12. / 7 The extra goes straight to the balance, so interest shrinks. /
8 Paid off in 23 years and 9 months: about 6 years early. / 9 Interest falls to about $442,000. That's $143,000
saved. / 10 First, check your loan has no prepayment penalty. / 11 Keep an emergency fund, and clear higher-interest
debt first. / 12 Then ask your lender to apply the extra to principal. (loops into 1)

NOTE: the brief said "≈ $2,738 a month"; the old spec's formula gives $2,736.85 = $2,737 (its own description
prints $2,737). The film says and shows $2,737.

## Progress
- [x] facts.py (old asserts + checks of every string shown), script.json (+ fact_notes), photos.json (P01 house,
      CC BY 2.0), fonts/ + LICENSES.txt, meta.json (title = old title, 47 chars)
- [x] voice (Chatterbox, 21 Dec): 12/12 lines 1.00 on small.en. medium.en beam 5 (audio/medium_check.py ->
      audio/voice_check_medium.json): line 9 "...four hundred forty-two thousand: one hundred forty-three thousand
      saved" heard "400 AL42,000, 100 AL43,000" (small.en beam 5 + prompt: "$400,042,000") -> reworded with "That's"
      and re-voiced alone (--only T09_saved, KEEP_TAKES=1 voice): both models now hear "$442,000. That's $143,000
      saved". All 12 lines word for word on medium.en. Gaps after line 2 (0.45 s) and 9 (0.75 s) for the two pull-backs.
- [x] word_times.py -> audio/words.json
- [x] make_board.py, scene.py; 4 rounds of probes + strips of every big move + an automatic edge check
      (scratchpad tools/edgecheck.py: lettering cut by the 6.6 % / 65.5 % bands or outside 5-88 % while the camera
      rests): 0 issues. Fixes so far: key/photo overlap in B; B framed from its top (A's kicker was cut at the top);
      B starts below what A's frame shows (the loop's last frame showed B's photo); labels on the strips; values
      above the strips; E framed whole for line 7; lender note on two lines; wall pencil X marks removed.
- [x] final render #1 (5 min + 63 s captions): 21 frames + close crops of out/final_captions.mp4 checked. Fixed: a
      double whoosh at the loop whip (scene cue + auto cue 0.25 s apart; scene cue removed); two stacked ≈$???,???
      placeholders in D (the $143,000 one now waits until $442,000 has landed); the dated source line in C is now
      written on "US" instead of "late" (on screen ~0.7 s longer).
- [x] final render #2 (198 s + 63 s captions): 22 frames checked (first, last, one per line, the pull-backs, the
      whip): top text >= 8 % at rest, nothing readable right of 88 % or left of 5 %, caption band 72-86 % plain wall,
      no overlapping labels, placeholders until spoken, numbers land whole. Loop seam: blurred mean diff 0.82/255, p99
      3. Whole mix transcribes word for word (small.en beam 5). Automatic edge check: 0 issues.
- [x] meta.json: title = old title (47 chars), description 2,140 bytes (2,633 with upload.py's credit/footer block),
      9 tags, 6 localizations (titles <= 56 chars), thumb_t 1.0, thumb_cut 1.0 (0.67 tried: visible seams on the wall).
- [x] film_spec.py -> pipeline/specs/117_mortgage_prepay.json, output/117_mortgage_prepay.mp4 (83 MB),
      output/117_mortgage_prepay_thumb.png (1.49 MB, 810x1440, looked at: headline, ≈$143,000 and the tape read on a
      phone).
- [x] credits.md written by hand after `final` (P01 credit, no recreations, drawn items, fonts, voice).
- [x] intermediates deleted (out/chunks, out/burn, out/probe); out/final.mp4 + out/final_captions.mp4 kept

DONE 21 Dec 2026 (not uploaded, not scheduled, not committed).

## Layout (scene.py)
Left column: the tape at XT=-3700 (zero at y=330, 450 px a foot), content beside it: A hook (frame 0 + loop), B the
loan (photo, key 1 FOOT = 1 YEAR / 1 INCH = 1 PAYMENT, $400,000), F the end of the tape (30 YEARS = 360 PAYMENTS by
the case; line 8: reel to 23' 9", 23 YRS 9 MO, bracket ≈6 YEARS EARLY, old end in dashed pencil, labels struck).
Right column XR=2600, top down: G BEFORE YOU PREPAY (10-12), C 7.28% + $2,737 (3-4), D the strips (5, 9), E 13 NOT 12
+ EXTRA -> BALANCE, INTEREST = BALANCE x 7.28% ÷ 12, INTEREST down (6-7).
Camera: A -> B -> pull back down the whole tape on "thirty" -> C -> D -> E -> F (reel) -> D (tear) -> whole wall ->
G -> whip left onto the frame-0 key of A (the last 0.6 s hold it frame by frame).

## Notes
- Scratch: /tmp/claude-0/-home-user/c283dfc0-975e-58fb-a197-58d88a110d6f/scratchpad/117/ (sheet.py, edgecheck.py)
- Do NOT upload / schedule / commit (caller does it). pipeline/remake_queue.json status not touched.
- Old spec pipeline/specs/048_mortgage_prepay.py was only read, never run.
- `film_build.sh final` re-runs fetch_commons credits and overwrites credits.md: write credits.md after it.
