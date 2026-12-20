# 111_car_depreciation: state (resume from here)

Remake of 068_car_depreciation ("How Much Value Does a New Car Lose? About $14,000"). Pillar money_math, USD, global
viewer. Airs Mon 28 Dec 2026 06:30 IST (Sun 8 PM ET). No new research: facts.py copies the old spec's constants,
source comments and asserts; every on-screen string is pinned there.

## Look: THE USED-CAR LOT AT NIGHT
A car lot seen from straight above under sodium lamps (make_board.py: dark asphalt, packed aggregate in black binder,
tar-snake crack seal, sealcoat mottle). Everything is road paint or lot furniture: white thermoplastic stall lines and
Highway-Gothic lettering (Overpass), yellow no-parking hatch, a double yellow line, concrete wheel stops, pennant
strings, oil stains. Drawn top-down cars (no brand): the film's unit is the car itself; in the bay of year y the car
is solid for KBB's value-left share of its length and only a dashed outline behind it, the year's own lost slice
hatched bright yellow. The double yellow line through the cut points IS the depreciation curve. Red paint = money
gone. Grease marker (Permanent Marker) on glass and tags; a drawn window sticker; two photo prints (CC BY 2.0).
Not used before: jars/taps (106), snowball (L022), teal counter (103), cinder track (104), marble (105), glass desk
(107), charred cedar (108), cutting mat (109), indigo tiles (110), film strip (L023), dashboard (102).

## Script (12 lines, 124 spoken words, one line per take) -- see script.json
1 The average new car loses about $14,000 in two years. / 2 Its price in October: a record $51,109. / 3 After one
year, it keeps 84%: Kelley Blue Book's average. / 4 That's about $8,200 gone. / 5 After two years, 72%: $14,311
gone. / 6 But the drop slows every year. / 7 Year one: about $8,200. Year three: about $5,600. Year five: about
$3,600. / 8 The first owner pays the steepest part. / 9 A car that's two or three years old skips that part. /
10 And each extra year you keep one loses less. / 11 Real cars vary: some lose far more, some far less. / 12 So
before you buy, check your model's resale value, because (loops into line 1)

NOTE: the old spec's comment says the two-year loss is "14,310"; 51,109 x 0.28 = 14,310.52, which rounds to $14,311
(= $51,109 - $36,798 as shown). The film says and shows $14,311.

## Progress
- [x] facts.py (runs, all old asserts pass + checks of every string shown), script.json (+ fact_notes), photos.json
      (P01 showroom crop, P02 used-car lot crop, both CC BY 2.0), fonts/ + LICENSES.txt, meta.json stub
- [x] voice (Chatterbox, 20 Dec): 12 lines, 42.06 s. Build check (small.en) 1.00 on 11 lines, line 11 0.90 ("vary"
      heard "bury"); medium.en beam 5 (audio/medium_check.py -> audio/voice_check_medium.json): every number and
      "vary" heard right. Line 10 was re-worded ("each extra year you keep one loses less" read as "you keep, one
      loses less") to "Keep a car longer, and each year loses less." and re-voiced alone (--only T10_keep, 1.00).
- [x] word_times.py -> audio/words.json
- [x] make_board.py (asphalt.png + car_<kind>[_ghost].png + cars.json), scene.py; 3 rounds of probes (one still per
      line) + strips of every big move. Fixes: row frames height-limited so the row above sits under TopBand; veils
      narrowed to the left column (they hid the gap labels); E veiled until line 11; CaptionBand from 65.5 %;
      header made narrower; P02 moved to E; key tag pushed in on "resale".
- [x] final render #1 (6 min + 70 s captions): 24 frames + close crops checked. Fixed: sticker footer ran off the
      paper; ride-down frames now hold at each stop (no row glides through the top band while being read); row frame
      bottoms stop above the next bay's labels.
- [x] final render #2: 35 frames checked (top text >= 8.5 %, nothing right of 88 % or left of 5 % except cars at the
      gap edge, caption band empty, no cut words). Loop seam: blurred mean diff 3.7/255 (the muxed file ends 3 frames
      before the voice, the end key never showed) -> the last 0.6 s now hold the frame-0 key frame by frame.
- [x] final render #3 (21:21): loop seam blurred mean diff 1.18/255, p99 4 (grain only); 14 more frames checked.
- [x] meta.json (title 49 chars, description 1,692 bytes / 2,320 with upload.py's credit block, 10 tags,
      6 localizations <= 57 chars, thumb_t 1.0, thumb_cut 1.0: 0.67 / 0.62 left visible seams)
- [x] film_spec.py -> pipeline/specs/111_car_depreciation.json, output/111_car_depreciation.mp4 (165 MB),
      _thumb.png (1.71 MB, 685x1218, looked at). tools/film_thumb.py got one more fallback (shrink by 0.92 until
      under 1.9 MB, only when the 3/4 version is still too big): the asphalt grain made even 810x1440 2.37 MB.
- [x] intermediates deleted (out/chunks, out/burn, probes); out/final.mp4 + out/final_captions.mp4 kept

DONE 20 Dec 2026 (not uploaded, not scheduled, not committed).

## Layout (scene.py)
Left column XL=-2600: A hook (frame 0 + loop), B price (sticker + showroom print P01, RECORD stamp), E real cars vary
(four cars nose-up with "?" and ??%, the used-lot print P02 and the key tag).
Right column XR=3300: C the row of six bays (header VALUE LEFT / KBB AVERAGE / KBB 30% quote; bays NEW..5 YRS, cars
cut to RESIDUAL, aisle labels year / % / worth / red loss; the double yellow line; FIRST OWNER and 2-3 YRS OLD
brackets in the gap left of the bays; KEEP IT LONGER lane arrow below bay 5).
Camera: A -> B -> C rows 0-1 -> rows 0-2 -> whole row -> ride down (rows 0-2, 1-4, 2-5) -> rows 0-2 + gap -> rows 2-3
+ gap -> rows 3-5 + arrow -> E -> key tag -> whip to the frame-0 key (camera(dur) == camera(0)).

## Notes
- Scratch: /tmp/claude-0/-home-user/c283dfc0-975e-58fb-a197-58d88a110d6f/scratchpad/111/
- Do NOT upload / schedule / commit (caller does it). pipeline/remake_queue.json status not touched.
