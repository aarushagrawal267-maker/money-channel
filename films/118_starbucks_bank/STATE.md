# 118_starbucks_bank: state (resume from here)

Remake of 060_starbucks_bank ("Is Starbucks a Bank? Its $1.7B Interest-Free Loan"). Pillar business (business
breakdown), USD, global viewer. Airs Wed 30 Dec 2026 18:30 IST (8 AM ET). No new research: facts.py copies the old
spec's 10-K constants, source comments and asserts; every on-screen string is pinned there.

## Look: THE CLOAKROOM WALL
The back wall of an old theatre's cloakroom under one warm lamp (make_board.py: oxblood-lacquered tongue-and-groove
beadboard, V-grooves and beads every 320 world px, brushed lacquer streaks, end joints, scuffs and chips). Money handed
over now and claimed later hangs on cast-brass coat hooks: printed CLAIM TICKETS on twine (Abril Fatface figures, Asap
Condensed labels, letterpress red / navy ink on buff, salmon, pink, pale-blue and white card, punched hole, perforated
stub), two ROLLS of tickets on brass brackets whose strips unroll to scale (in vs out), wooden CLIP HANGERS holding the
photo prints and the 10-K page (recreation, Libre Caslon), a red rubber stamp, and signwriter's lettering painted on
the wall (Limelight: cream, brass for key words). No Starbucks logo, green branding or cups drawn (only the two
credited photos show a card and a store). Not used before: no cloakroom / hooks / claim-ticket world in any film.

## Script (13 lines, 122 spoken words, one line per take, 42.5 s) -- see script.json
1 Is Starbucks a bank? It owes customers $1.7 billion in drinks. / 2 That's gift card and app balances, plus unused
loyalty Stars. / 3 About $15 billion went in last year. / 4 Nearly all came back out. / 5 It's deferred revenue: it
becomes revenue when you spend it. / 6 You pay today. You get the latte later. / 7 Its debt cost Starbucks $531
million in interest. / 8 But on your card money, it pays zero. / 9 Some balances are never spent. That's called
breakage. / 10 That added $222 million in revenue last year. / 11 So, a bank? Not quite. It's prepaid money, held
interest-free. / 12 The lesson: preloaded money earns no interest. Load only what you'll spend. / 13 And look for
businesses that get paid before they deliver. (loops into 1)

## Progress
- [x] facts.py, script.json (+ fact_notes), photos.json (P01 card, P02 store; CC BY 2.0; recreation + illustrations),
      fonts/ + LICENSES.txt, meta.json (title = old title, 49 chars; description 2,378 bytes; 10 tags; 6 localizations
      <= 57 chars; thumb_t / thumb_cut)
- [x] voice (Chatterbox, 21 Dec): round 1 small.en 13/13 >= 0.9; medium.en beam 5 heard every line word for word except
      line 2 "unused Rewards Stars" -> "reward stars" (both models; the s sounds merge) -> reworded "unused loyalty
      Stars" and re-voiced alone (--only T02_what, KEEP_TAKES=1 voice). Now medium.en (audio/voice_check_medium.json)
      word for word on all 13 lines; audio/voice_check.json = small.en rows for all 13 lines (line 12 0.89 is only
      "pre-loaded" hyphenated). Starbucks, breakage, deferred revenue all heard right. First medium run kept in
      scratch voice_check_medium_first.json.
- [x] word_times.py -> audio/words.json (W(12, "Load") matched "preloaded": the scene uses "only")
- [x] make_board.py, scene.py; 4 rounds of probes + strips of all 12 moves; edgecheck: only the wide pull-back heading
      at 7.7 % (inside the 7 % rule)
- [x] final #1: 27 frames + crops checked. Fixed: ILLUSTRATION note read as a label of BREAKAGE (now under the grid's
      heading, fades before line 10); B tags hung over the next hook (smaller hooks, more pitch); the US CARDS note
      sat on the band edge in the pull-back (fades before it).
- [x] final #2: 28 frames + crops checked (clean). Loop seam blurred mean diff 1.0/255, p99 3. Whole mix small.en beam 5:
      word for word except "reward stars" (line 2, fixed by the re-voice) and "costs" for "cost" (line 7; t+s merge in
      the mix, the line clip is heard "cost" by both models). Strip print made smaller (CHECK words touched).
- [x] final #3 (after the line-2 re-voice; 42.53 s): 27 frames + close crops of out/final_captions.mp4 checked (top text
      >= 7.7 % at rest, nothing readable right of 88 % or left of 5 %, caption band 72-86 % plain wall, no colliding
      labels, placeholders until spoken, figures land whole). Loop seam: blurred mean diff 0.99/255, p99 3. Whole mix
      small.en beam 5: word for word except "costs" for "cost" in line 7 (t+s merge; the line clip reads "cost").
- [x] film_spec.py -> pipeline/specs/118_starbucks_bank.json, output/118_starbucks_bank.mp4 (90.5 MB),
      output/118_starbucks_bank_thumb.png (1.76 MB, 810x1440, looked at: question, $1.7B and 0% read on a phone;
      thumb_cut 0.67 tried: visible vignette seams, so 1.0). upload.build_body() description: 2,987 bytes.
- [x] credits.md (hand-written: photos + recreation + drawn items + fonts + voice). NOTE: `film_build.sh final` re-runs
      fetch_commons credits and overwrites credits.md: restore it from scratch/118/credits.md if re-rendered.
- [x] intermediates deleted (out/chunks, out/burn, out/probe); out/final.mp4 + out/final_captions.mp4 kept

DONE 21 Dec 2026 (not uploaded, not scheduled, not committed).
## Layout (scene.py)
Left column XL=-2300 (top down): A hook (frame 0 + loop), B what's on the hooks (2), C in/out rolls (3-4), D the 10-K
page (5), E the double ticket (6). Right column XR=2300 (top down): I lesson (12-13), H A BANK? NOT QUITE (11), G hook
grid + BREAKAGE + $222M (9-10), F $531M vs $0 (7-8).
Camera: A -> B -> C -> D (page, push on "becomes") -> E -> right to F -> G -> wide over both columns on "So, a bank?"
-> H -> I -> whip left onto the frame-0 key of A (the last 0.6 s hold it frame by frame).

## Notes
- Scratch: /tmp/claude-0/-home-user/c283dfc0-975e-58fb-a197-58d88a110d6f/scratchpad/118/ (tools/sheet.py, edgecheck.py, frames.py)
- Do NOT upload / schedule / commit (caller does it). pipeline/remake_queue.json not touched.
- Old spec pipeline/specs/060_starbucks_bank.py was only read, never run.
- `film_build.sh final` re-runs fetch_commons credits and overwrites credits.md: write credits.md after it.
- Textures are tiled with drawImageRect (tile_rect); never fill with img.makeShader (slow in this skia build).
