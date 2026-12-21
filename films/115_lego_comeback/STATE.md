# 115_lego_comeback: state (resume from here)

Remake of 065_lego_comeback ("Why LEGO Almost Went Bankrupt (and How It Came Back)"). Pillar case_study, USD with DKK,
global viewer. Airs Tue 29 Dec 2026 18:30 IST (8 AM ET). No new research: facts.py copies the old spec's constants,
source comments and asserts; every on-screen string is pinned there.

## Look: THE WORKSHOP PEGBOARD (shadow board)
The back wall of a toy-maker's workshop under a warm lamp: brown oiled tempered hardboard punched with quarter-inch
holes on one-inch centres (make_board.py: peg.png, holes on a 256 world px grid at 128 + 256 i). It is a SHADOW BOARD:
every thing that hangs on it has its outline painted behind it (dark fill, cream rim), so when a thing is taken off
its hook the empty outline stays. Type is signwriter's PAINT brushed onto the board (Sofia Sans Condensed Black;
the holes go through the paint): cream for words, red for losses, green for profit. Small labels are ENGRAVED
LAMINATE PLATES screwed to the board (Fjalla One; white / red / green / black). Revenue is three PINE BOARDS on
chrome shelf brackets, cut to scale, with lumber-mill ink stamps. A steel wall CASH cabinet opens nearly empty.
Report pages (recreations, Crimson Text) hang on bulldog clips. The ventures (a LEGOLAND print, a generic game
controller, a film reel) hang in a row of outlines above the brick print, tied to it by bungee cords stretched thin;
they come off their hooks one by one, their cords snap back, and red plates (70% SOLD, OUT, OUT) are screwed over the
empty outlines. No LEGO brick artwork, studs, minifigures or logo drawn anywhere (only
the credited photos show LEGO products and a store). Not used before: no pegboard / shadow board in any film.

## Script (12 lines, 123 spoken words, one line per take, 38.97 s) -- see script.json
1 In 2004, LEGO lost over $320 million. / 2 Sales had fallen by a third in two years. / 3 By 2003, it was virtually
out of cash. / 4 The company's own report: its most serious financial crisis to date. / 5 It had spread into theme
parks, video games and films. / 6 The fix was doing less. / 7 It sold 70% of the LEGOLAND parks to Blackstone. /
8 Games and films were contracted out; about 1,000 jobs went. / 9 And it went back to the classic brick. / 10 By 2005,
under CEO Jørgen Vig Knudstorp, it was back in profit. / 11 2025: a record profit, about $2.5 billion. / 12 The lesson:
spread too thin? Go back to what customers pay for. (loops into 1)

## Progress
- [x] facts.py (old asserts + checks of every string shown), script.json (+ fact_notes), meta.json (title = old title,
      52 chars; description 2,389 bytes; 11 tags; 6 localizations <= 53 chars; thumb_t 0.4, thumb_cut 1.0),
      photos.json (P01 bin of bricks -> the lesson, P02 LEGOLAND Billund -> PARKS, P03 classic bricks -> THE CORE,
      P04 LEGO store -> 2025; all CC BY 2.0; recreations + illustrations), fonts/ + LICENSES.txt, make_board.py
- [x] voice (Chatterbox, 21 Dec): round 1 small.en 1.00 on 10 lines; line 4 "LEGO's own report" heard "A LEGO's own
      report" by small.en AND medium.en -> reworded "The company's own report: ..." and re-voiced (--only T04);
      line 10 name: 3 spellings tested in a scratch project with the same seed; "Yorgen Vig Knudstorp" heard closest
      (small.en "Jorgen Vig Knudstorp") -> that take replaced T10 (the old one heard "Vicnud Storp"); KEEP_TAKES=1
      voice. audio/voice_check.json = merged small.en rows; audio/voice_check_medium.json = medium.en beam 5.
- [x] word_times.py -> audio/words.json
- [x] scene.py; 4 rounds of probes (one still per line) + strips of all 12 camera moves. Fixes: hook without photo
      (numbers bigger), SALES plate no longer over the word, cabinet narrower and door to 122 deg (it left the frame),
      page push boxed to the sentence + 2-line RECREATION plate, ventures 3 across (slot verdicts 70% SOLD / OUT / OUT,
      details on wide plates under the row: "SOLD OUT OUT" read as one phrase before), reel hung 2 holes lower (it
      overlapped DO LESS), L6/L7/L8 framed from DO LESS down (DO LESS was cut at the top), F got a to-scale painted
      chart (2004 loss vs 2005 profit) and holds 0.2 s longer, core quote plate in 2 lines (was cut at the sides).
- [x] final render #1 (233 s incl. sfx, mix, captions): 24 frames + close crops of out/final_captions.mp4 checked. Fixed:
      the F source plate reached the left edge (now 2 lines); the report page's last grey row ran past the page bottom
      (page height now fitted to its rows); the page push now frames clip to RECREATION plate (it cut the plate's second
      line at the caption band).
- [x] final render #2: 28 frames + close crops checked (top text >= 9 % at rest, nothing readable right of 88 % or left
      of 5 %, caption band 72-86 % plain board, no colliding labels, placeholders until spoken, figures land whole).
      Loop seam: blurred mean diff 1.17/255, p99 4 (grain only). Whole mix transcribes word for word (small.en beam 5),
      incl. "Jorgen Vig Knudstorp".
- [x] film_spec.py -> pipeline/specs/115_lego_comeback.json, output/115_lego_comeback.mp4 (97.7 MB),
      output/115_lego_comeback_thumb.png (1.75 MB, 810x1440, looked at: question + both figures read on a phone).
      upload.build_body() description with photo credits: 3,289 bytes.
- [x] credits.md (hand-written: photos + recreations + drawn items + fonts + voice). NOTE: `film_build.sh final` re-runs
      fetch_commons credits and overwrites credits.md with a bare table: restore it from this version if re-rendered.
- [x] intermediates deleted (out/chunks, out/burn, out/probe); out/final.mp4 + out/final_captions.mp4 kept

DONE 21 Dec 2026 (not uploaded, not scheduled, not committed).

## Layout (scene.py)
Left column XL=-2176 (top down): A hook (frame 0 + loop), B sales boards (2), C cash cabinet (3), D report page (4).
Right column XR=2432 (top down): Lsn lesson (12), H 2025 record (11), F 2005 + chart (10), E shadow board (5-9).
Camera: A -> B -> C -> D -> E (5 row, 6 DO LESS + row, 7-8 + detail plates, 9 core) -> F -> H -> Lsn -> whip left
onto the frame-0 key of A (the last 0.6 s hold it frame by frame).

## Notes
- Scratch: /tmp/claude-0/-home-user/c283dfc0-975e-58fb-a197-58d88a110d6f/scratchpad/115/
- Do NOT upload / schedule / commit (caller does it). pipeline/remake_queue.json status not touched.
- Old spec pipeline/specs/065_lego_comeback.py was only read, never run.
