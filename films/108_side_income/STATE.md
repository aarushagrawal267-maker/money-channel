# 108_side_income: state (resume from here)

Remake of 043_side_income ($500/month side income, spent vs invested, 10 years). Airs Sat 26 Dec 2026 22:30 IST.
No new research: facts.py copies the old spec's grow() and asserts; every on-screen string is checked there.

## Look: THE HONEY HOUSE WALL
Charred-cedar (yakisugi) wall boards under a warm lamp (make_board.py). Pine hive frames hang on it, full of dark
empty comb. ONE CELL = $500 (one month of the gig); one column = one year. Your own deposits fill cells with
IVORY wax caps; growth fills cells with glowing AMBER honey (to scale: growth[y] / 500 cells per year, 0.38 -> 10.76).
Stencil-painted cream lettering (Stardos Stencil), grease-pencil crayon notes (Caveat Brush), kraft tags on twine
(Archivo Narrow), one photo print (P01 freelancer at dusk, CC BY 2.0 homethods). Red crayon = spent / the catch.
Not used before: no jars/taps (106), snowball (L022), counter (103), track (104), marble (105), glass desk (107).

## Script (12 lines, 112 words, one line per take)
See script.json. Hook: "$500 a month on the side: spent, or about $85,500?" Loop line 12 -> line 1.

## Progress
- [x] facts.py (runs, all asserts pass), script.json, meta.json (stub), photos.json (P01), fonts/
- [x] voice (Chatterbox, 20 Dec): 12/12 lines match 1.00 (audio/voice_check.json); 37.35 s
- [x] second check: Whisper medium.en beam 5 per line, every number heard right (audio/voice_check_medium.json;
      script: scratchpad medium_check.py, copied below)
- [x] word_times.py -> audio/words.json
- [x] make_board.py (charwood.png), scene.py; probes + strips of every move checked (20 Dec)
- [x] final render #1 (20 Dec, 6 min render + 1.5 min captions); 25 frames + crops of out/final_captions.mp4 checked
- [x] loop fix: the last camera key is shifted by the engine's handheld-wobble difference, so camera(dur) == camera(0)
- [x] final render #2 (after the loop fix): 26 frames re-checked; first/last frame match (blurred p99 diff 3.3/255)
- [x] meta.json full (title 54 chars, description, tags, 6 localizations <= 60 chars, thumb_t 1.0, thumb_cut 1.0)
- [x] film_spec.py -> pipeline/specs/108_side_income.json, output/108_side_income.mp4 + _thumb.png (thumb_cut 1.0: a
      lower cut left seams); upload.build_body dry run: description 1,980 bytes with the credit block
- [x] intermediates deleted (out/chunks, out/burn, probes); out/final.mp4 kept for tools/film_thumb.py

DONE 20 Dec 2026 (not uploaded, not scheduled, not committed).

## Layout (scene.py)
Left column XL=-2600: A hook (frame 0 + loop), B gig (photo, comb piece, $500, AFTER TAX tag), C SPENT frame.
Right column XR=2600: E NO SHORTCUT tally (top), D INVESTED frame (level with C) with the gap labels (7%, ASSUMED tag,
THE CATCH, YEAR 1 +$190) between the columns and YEAR 10 / GROWTH / YOURS right of the frame; ≈ $85,500 above.
Camera: A -> B -> C -> whip right to D (build, rise to the total, catch, year 1, year 10, whole D) -> E -> A.

## Notes
- Scratch: /tmp/claude-0/-home-user/c283dfc0-975e-58fb-a197-58d88a110d6f/scratchpad/108/
