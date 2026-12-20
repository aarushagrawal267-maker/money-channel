# 112_mcdonalds_rent: state (resume from here)

Remake of 056_mcdonalds_rent ("Is McDonald's a Real Estate Company? $10.4B in Rent"). Pillar business (business
breakdown), USD, global viewer. Airs Mon 28 Dec 2026 18:30 IST (8 AM ET). No new research: facts.py copies the old
spec's constants, source comments and asserts; every on-screen string is pinned there.

## Look: THE SURVEYOR'S PLAT
A county plat inked on drafting linen (make_board.py: ivory tracing cloth with a fine weave, a little age and sizing
mottle), seen straight on under a warm lamp. The whole board is one plat of an imaginary town: blocks of lots
separated by streets (MAIN ST runs down the middle), each block is one beat. Everything is drafting: black India ink
for lot lines, dimension lines, lettering (Antonio for the big drafted figures, Architects Daughter for the
draughtsman's hand, IBM Plex Sans Condensed for printed small type, Cinzel in the title block); RED ink = what
McDonald's holds (property lines dash-dot, hatched land and buildings, rent); BLUE ink = the restaurant business
(franchisees, kitchens, royalties); graphite grey = everything else. Photo prints held by round drafting dots, an
engineer's boxwood scale as the money axis, a north arrow, a title block for the lesson.
Not used before: no light drafting-linen board, no plat or survey in any film (093 was a blue blueprint sheet).

## Script (12 lines, 120 spoken words, one line per take) -- see script.json
1 In 2025, McDonald's collected $10.4 billion in rent. / 2 So is it really a burger company? / 3 About 95% of its
45,000 restaurants are franchised. / 4 Franchisees run them. McDonald's usually owns or leases the land and building.
/ 5 In its core markets, it owns over half the land and most buildings. / 6 So franchisees pay McDonald's
royalties, and rent. / 7 Royalties: $6 billion. Rent: $10.4 billion. / 8 Now the twist: rent beats the sales of
every restaurant McDonald's runs itself. / 9 Together, those sold $9.7 billion. / 10 And franchised restaurants made
about 91% of its restaurant margins. / 11 The lesson: judge a company by how it gets paid, / 12 and ask who owns the
asset everyone else needs. (loops into line 1)

## Progress
- [x] facts.py (old asserts + checks of every string shown), script.json (+ fact_notes), photos.json (P01 exterior,
      P02 counter, both dave_mcmt CC BY 2.0), fonts/ + LICENSES.txt, meta.json stub
- [x] voice (Chatterbox, 20 Dec): 12 lines, 42.72 s. Build check (small.en) 1.00 on 11 lines, line 4 0.92 (heard
      "Franchises run them"); medium.en beam 5 (audio/medium_check.py -> audio/voice_check_medium.json): every line,
      number and name heard right, line 4 "Franchisees run them" correct. No re-voice needed.
- [x] word_times.py -> audio/words.json
- [x] make_board.py (linen.png), scene.py; probes of every line + strips of every move (2 rounds). Fixes: sizes fitted
      to Antonio's real widths (cap 0.86 em), street names removed (they sat at the frame edges), line-2 push kept
      inside A (the $10.4B row was cut by the caption band), BUILDING / LAND labels moved into the parking strip,
      E's third parcel ruled off as "VS. SALES AT ITS OWN RESTAURANTS" (it is not paid by franchisees), the red
      RENT > SALES drop line starts under the rent bar, lesson lines land on "ask" / "everyone", loop whip 0.6 s.
- [x] final render #1 (4 min 19 s incl. captions): 21 frames + close crops of out/final_captions.mp4 checked; one stray
      mark fixed (the BUILDING arrow hid under the blue tag and showed as a red tick). Thumbnail with thumb_cut 0.67
      left visible seams -> thumb_cut 1.0.
- [x] final render #2: 31 frames + close crops checked (top text >= 9 %, nothing right of 88 % except the dashed street
      centre lines, nothing readable left of 5 %, caption band empty, no cut words except mid-whip blur, no colliding
      labels). Loop seam: blurred mean diff 0.44/255, p99 2 (the last 0.6 s hold the frame-0 key frame by frame).
- [x] meta.json (title 51 chars, description 2,258 bytes / 2,877 with upload.py's credit block, 10 tags,
      6 localizations <= 56 chars, thumb_t 1.6, thumb_cut 1.0)
- [x] film_spec.py -> pipeline/specs/112_mcdonalds_rent.json, output/112_mcdonalds_rent.mp4 (82.8 MB),
      _thumb.png (1.51 MB, 810x1440, looked at: the hook frame, no seams)
- [x] credits.md (photos + drawn items + fonts + voice), photos.json illustrations
- [x] intermediates deleted (out/chunks, out/burn, out/probe); out/final.mp4 + out/final_captions.mp4 kept

DONE 20 Dec 2026 (not uploaded, not scheduled, not committed).

## Layout (scene.py)
Left column XL=-2300 (blocks 3400 wide, MAIN ST between the columns): A hook (frame 0 + loop), B 95% (20 lots),
C who holds what (site plan, counter print P02 inside the red-walled building). Right column XR=2300, placed top-down
from G0 = -900: G title block (lesson), F margins, E parcels on the boxwood scale (lines 6-9), D 56% / 80% grids.
Camera: A -> B -> C -> D -> E (pushes per line) -> F -> G -> 0.6 s whip onto the frame-0 key (camera(dur) ==
camera(0)). Every block is framed by frame() between 8.5-64.5 % of the height and 6-86 % of the width.

## Notes
- Scratch: /tmp/claude-0/-home-user/c283dfc0-975e-58fb-a197-58d88a110d6f/scratchpad/112/
- Do NOT upload / schedule / commit (caller does it). pipeline/remake_queue.json status not touched.
