# 109_sara_blakely: state (resume from here)

Remake of 047_sara_blakely (Sara Blakely, $5,000 in savings -> Spanx). Pillar founder, USD. Airs Sun 27 Dec 2026
06:30 IST (8 PM ET). No new research: facts.py copies the old spec's constants, comments and asserts; every
on-screen string is pinned there.

## Look: THE CUTTING TABLE
A deep bottle-green self-healing cutting mat under a warm work lamp (make_board.py: one-inch grid, heavier line
every 5 inches, dashed half-inch lines, faint 45-degree guides, healed knife scores). On it, everything a dressmaker
uses: a TISSUE sewing pattern of a pair of pantyhose with a dashed CUT HERE line across the ankles (the shears run
along it and the feet come off), dressmaker's straight pins with glass heads, a yellow TAPE MEASURE (one inch = one
year, 2000 -> 2012), strips of wide cream ELASTIC laid along the grid to scale (one square = $1M of reported
sales), mill SWATCH CARDS with rubber stamps, a white satin CARE LABEL ("100% OWNED"), a small portable TV that
switches on (Oprah, Nov 2000), a dashed tailor's HEM LINE at $1 billion, and TAILOR'S CHALK for the words
(Permanent Marker for figures/headings, Kalam Bold for notes), printed tissue slips (Barlow Condensed) for credits
and sources. Three photo prints pinned to the mat: Sara Blakely 2012 (david_shankbone, CC BY 2.0), a generic fax
machine (Yortw, CC BY 2.0), a Spanx store cropped below its sign (JeepersMedia, CC BY 2.0).
Not used before: jars/taps (106), snowball (L022), shop counter (103), cinder track (104), marble (105), glass
desk (107), charred-cedar hive wall (108); also not concrete (100), gym floor (101), dashboard (102), LEDs (097),
kraft carton (098), walnut desk (099), darkroom (095), certificate (094), plum metal (096).

## Script (13 lines, 124 words, one line per take) -- see script.json
1 $5,000 in savings. $1.2 billion. How? / 2 fax machines, 7 years / 3 problem: fitted white pants; fix: cut the
feet off / 4 2000, bet her savings / 5 mills said no, one made a prototype / 6 Nov 2000 Oprah's Favorite Things /
7 reported sales $4M, $10M / 8 2012 Forbes youngest self-made woman billionaire / 9 still all hers / 10 estimates
move: Fortune, below $1B in 2020 / 11 Blackstone bought control, valuing Spanx at $1.2B / 12 lesson / 13 loop.

## Progress
- [x] facts.py (runs, all asserts pass), script.json (fact_notes per line), meta.json stub, photos.json (P01-P03)
- [x] fonts/ (chalk, note, print, printb, satin + LICENSES.txt), make_board.py -> assets/prep/mat.png
- [x] voice (Chatterbox, 20 Dec): 13/13 lines match 1.00 except line 2 0.89 (Whisper writes 'Sarah' for 'Sara': same
      sound); 42.0 s. medium.en beam 5: every name and number heard right (audio/voice_check_medium.json,
      script audio/medium_check.py)
- [x] word_times.py -> audio/words.json
- [x] scene.py; probes (one still per beat, 3 rounds) + strips of every move checked (20 Dec)
- [x] final render (20 Dec, ~8 min + captions); 27 frames + close crops of out/final_captions.mp4 checked: top line
      >= 7 %, nothing right of 88 %, caption band empty, slips' pins clear of their text; first vs last frame: no jump
      (blurred mean diff 1.5/255, edges only: the slow end drift)
- [x] meta.json full (title 56 chars, description 2,892 bytes / 3,669 with upload.py's credit block, 10 tags,
      6 localizations <= 59 chars, thumb_t 1.3, thumb_cut 1.0: 0.67 left seams); film_spec.py ->
      pipeline/specs/109_sara_blakely.json, output/109_sara_blakely.mp4, output/109_sara_blakely_thumb.png (1.85 MB)
- [x] intermediates deleted (out/chunks, out/burn, probes); out/final.mp4 kept for tools/film_thumb.py

DONE 20 Dec 2026 (not uploaded, not scheduled, not committed).

## Layout (scene.py; ext[] holds each cluster's world box, asserted >= 1000 px apart)
Left column XL=-2600, going down: A hook (frame 0 + loop), B fax photo + 7 YEARS, C pantyhose pattern (cut, feet off,
2000 / AGE 29, $5,000 slip), D mill swatch pile NO / card YES / PROTOTYPE, D2 TV (NOV 2000, ON OPRAH).
Right column XR=2600, going up: E elastic $4M / $10M (level with D2: flat whip right), F tape 2000->2012 + BILLIONAIRE*
+ care label 100% OWNED, G hem line $1 BILLION / 2020, G2 store photo 2021 BLACKSTONE / $1.2 BILLION, H lesson.
Whip H -> A for the loop (last camera key shifted by the handheld-wobble difference: camera(dur) == camera(0)).
Props in the gutter only the whips pass over: a tomato pincushion (D2->E), a spool of thread (H->A).

## Notes
- Scratch: /tmp/claude-0/-home-user/c283dfc0-975e-58fb-a197-58d88a110d6f/scratchpad/109/
- Do NOT upload / schedule / commit (caller does it). pipeline/remake_queue.json status not touched.
