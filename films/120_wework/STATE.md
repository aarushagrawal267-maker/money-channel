# 120_wework: state (resume from here)

Remake of 052_wework ("WeWork: From a $47B Valuation to Bankruptcy"). Pillar case_study, USD, global viewer. Airs Thu
31 Dec 2026 06:30 IST (8 PM ET Wed). No new research: facts.py copies the old spec's constants, source comments and
asserts; every on-screen string is pinned there.

## Look: THE TOWER AT NIGHT
The glass curtain wall of an office tower seen face on from across the street at night (make_board.py: a seamless
tile of 32 bays x 25 floors, 160 x 200 world px per window, aluminium mullions, an opaque spandrel band at every slab,
the city faintly reflected and a little different in every pane, a few blinds down, a few dim offices). The windows
are the pixels: office lights switch on behind panes (lit.png interiors, tinted, fluorescent flicker, a blurred glow)
to spell the big figures in a 5 x 7 window font ($47B gold, $1.06 red) and to draw every bar to scale (one window or
floor = a stated amount). Words are projected onto the facade (Big Shoulders Display / Barlow Condensed, broken by the
mullions and spandrels). The three credited photos are shown across blocks of windows, floor by floor. A red vinyl
IPO banner unrolls down the facade and is rolled back up ("pulled"). No WeWork logo drawn (only the credited sign
photo shows it). Not used before: no tower facade / lit-window world in any film.

## Script (15 lines, 125 spoken words, one line per take, 46.3 s) -- see script.json
1 $47 billion in 2019. Bankrupt by 2023. Why? / 2 That was WeWork's price in a SoftBank funding round. / 3 It signed
office leases of about 15 years. / 4 Members signed much shorter deals. / 5 In 2018, it took in $1.8 billion. / 6 It
lost $1.9 billion. / 7 $1.06 lost per dollar of revenue. / 8 The twist: its future rent bill was about $47 billion too.
/ 9 When its filing revealed massive losses, the IPO was pulled. / 10 By 2023, space costs ate 74% of revenue. / 11 That
November, WeWork filed for Chapter 11. / 12 Liabilities: $18.7 billion. Assets: $15.1 billion. / 13 The lesson: a
company's valuation is an opinion. / 14 Profit and cash pay the bills. / 15 Forget that, and you go from... (loops into 1)

## Layout (scene.py)
Left column (bays -28..-6): A hook (frame 0 + loop), B SoftBank round + sign photo (2), C office leases: P02 + 15-window
lease row; members: P03 + blinking rows (3-4), D 2018 revenue vs net loss rows, $100M a window (5-6).
Right column (bays 5..27): F the rent stack, 47.2 floors lit red, $1B a floor, its label level with A's $47B (8);
E $1.06 below it (7); G IPO banner (9); H 10x10 windows, 74 turn red (10); I lights out + CHAPTER 11, liabilities vs
assets rows $1B a window (11-12); J lesson (13-14).
Camera: A -> B -> C -> D (down the left) -> E (right) -> up the stack on line 8 into a wide shot: gold $47B (A, lit again)
≈ 47.2 red floors -> G -> H -> I -> J -> line 15: every cluster lights again, pull back over the whole tower, push into
the frame-0 key of A (last 0.6 s hold it frame by frame). Clusters the camera leaves go dark (It.away) and relight at
the end of line 14.

## Progress
- [x] facts.py (old asserts + date checks + every string shown), script.json (+ fact_notes), meta.json (old title, 43
      chars; description 2,282 bytes; 10 tags; 6 localizations <= 50 chars; thumb_t 1.0, thumb_cut 1.0), photos.json
      (P01 Miami sign, P02 bare floor "WeWork Transbay", P03 Vancouver lounge; all CC BY 2.0), fonts/ + LICENSES.txt
- [x] voice (Chatterbox, 24 Dec): small.en >= 0.9 on all but 2 (SoftBank -> "soft bank", I-P-O -> "IPO": tokenising
      only) and 13 ("a valuation" heard "evaluation" by small.en AND medium.en). Line 13 reworded "a company's valuation
      is an opinion" (3 wordings tested in scratch v13/, same seed), the take swapped in, KEEP_TAKES=1 voice.
      medium.en beam 5 (0.5 s padding) on all 15 line clips: word for word (audio/voice_check_medium.json; line 9 0.82 =
      "I-P-O" vs "IPO" only). Round-1 files in scratch v13/.
- [x] word_times.py -> audio/words.json
- [x] make_board.py, scene.py; probes of every line + strips (A->B, D->E, line-8 ride, ending); edgecheck.py clean
- [x] final #1 (383 s render after bounding the glow layer: the whole-tower pull-back took 17 s a frame before):
      24 frames + crops of out/final_captions.mp4 checked. Fixed: the gold $47B "stutter" on "Bankrupt" blinked random
      windows, so the B read as a 3 for a frame -> now a uniform brown-out (shape kept); the stack's date note was ~1 %
      of the frame in the wide shot -> its own bigger line. Loop seam blurred mean diff 1.07/255, p99 4. Whole mix:
      medium.en word for word except "$1.6" for "a dollar six" (number formatting); small.en heard "violin" for
      "filing" (line 9; the banner's unroll slide sat on the "f") -> banner unrolls 0.35 s earlier, slide 0.22.
- [x] final #2 (46.3 s, 1389 frames, 407 s render): 24 frames + close crops of out/final_captions.mp4 checked (top text
      >= 7 % at rest, nothing readable right of 88 % or left of 5 %, caption band 72-86 % plain facade, figures land
      whole, placeholders until spoken, $47B brown-out keeps its shape). edgecheck.py: 0 issues. Loop seam blurred
      mean diff 1.07/255, p99 4 (grain only). Whole mix: small.en beam 5 word for word ("filing" fixed); medium.en word
      for word except "$1.6" for "a dollar six" (number formatting; the line clip reads "$1.06").
- [x] credits.md (hand-written, copied from scratch/120/credits.md AFTER `final`, which overwrites it)
- [x] film_spec.py -> pipeline/specs/120_wework.json, output/120_wework.mp4 (108.7 MB), output/120_wework_thumb.png
      (1.71 MB, 810x1440, thumb_t 1.0 = the hook, looked at: WEWORK / $47B / BANKRUPT read on a phone; thumb_cut 1.0).
      upload.build_body() description (dry run, nothing uploaded): 3,060 bytes.
- [x] intermediates deleted (out/chunks, out/burn, out/probe); out/final.mp4 + out/final_captions.mp4 kept

DONE 24 Dec 2026 (not uploaded, not scheduled, not committed).

## Notes
- Scratch: /tmp/claude-0/s/304593061043/scratchpad/120/ (tools/sheet.py, edgecheck.py, medium_check.py; v13/ tests)
- Do NOT upload / schedule / commit. Old spec 052 only read, never run.
- Textures tiled with drawImageRect (tile_rect); never image shaders.
