# 110_no_cost_emi: state (resume from here)

Remake of 045_no_cost_emi ("No-Cost EMI Explained: Who Really Pays the Interest?"). Pillar financing_traps, India
story told for a global viewer (₹ with one USD equivalent). Airs Sun 27 Dec 2026 18:30 IST (8 AM ET). No new
research: facts.py copies the old spec's constants, source comments and asserts; every on-screen string is pinned there.

## Look: THE WEIGH-HOUSE WALL
A wall of hand-made indigo glazed tiles (make_board.py: 12 x 12 tiles in a 2304 px image drawn at 7680 world px, one
tile = 640 world px; each tile its own glaze, pooled darker at the joints, a sheen band, fine crackle, wavy grout).
On it, everything an old weigh-house has: a big brass merchant's BALANCE hanging from a cast-iron bracket (fork,
pointer over an index plate whose left side turns red = YOU PAY, beam, chains, pans); brass knob WEIGHTS with the
rupees engraved (the interest, the brand's discount); red-painted cast-iron WEIGHTS for what the buyer pays (GST,
FEE); vitreous ENAMEL SIGNS on chains (cream with blue/red letters, red with cream); MANILA TAGS on string with
rubber stamps; a photo in a bulldog clip; an engraved BRASS PLATE; six payment tags on a string; a hardboard
CLIPBOARD with the typed RBI circular (a recreation, stamped RECREATION); a printed WEIGH TICKET; a brass wall lamp
and an iron pipe in the gutter. Colour = meaning: brass = interest and the discount that cancels it; red = what
the buyer pays / the catch; cream and blue = the rest. Fonts: Kadwa Bold (enamel), Rajdhani (engraving, ticket),
Pragati Narrow Bold (tags, stamps), Liberation Serif (the circular).
Not used before: jars/taps (106), snowball (L022), shop counter (103), cinder track (104), marble (105), glass desk
(107), charred cedar (108), cutting mat (109), nor any tiled wall or balance in earlier films.

## Script (13 lines, 118 words, 44.1 s, one line per take) -- see script.json
1 No-cost EMI still charges interest. So who pays it? / 2 SBI Card's example: ₹35,000, about $375, / 3 paid over 6
months at 14% a year. / 4 That's ₹1,386 of interest. / 5 The brand pays it, as a discount up front. / 6 So your six
payments still add up to ₹35,000. / 7 But the discount doesn't cover the tax. / 8 You pay 18% GST on that interest:
about ₹250. / 9 Often a processing fee too: HDFC lists ₹99 to ₹699. / 10 In 2013, India's central bank called zero
percent interest non-existent. / 11 So add up every payment, fee and tax, / 12 then compare with the price for
paying upfront. / 13 Remember: even a... (loops into line 1)

## Layout (scene.py; ext[] = cluster boxes)
Left column XL=-2600, going down: A hook (frame 0 + loop: 0% INTEREST sign dragged askew by the ₹1,386 weight, WHO
PAYS?), B example (photo P01 in a clip, the big price tag: ₹35,000, ≈ $375, stamps 6 MONTHLY EMIs / 14% PER YEAR),
C the balance (interest weight left on line 4, discount weight right on line 5 = level; THE CATCH sign line 7; GST
and FEE iron weights + the YOU PAY tag under the left pan lines 8-9), C2 under it (six ₹5,833 tags + the plate
6 x ₹5,833 ≈ ₹35,000 = THE PRICE, line 6; the balance is veiled meanwhile).
Right column XR=2600: E (top, level with A) THE CHECK sign + weigh ticket (lines 11-12); D under it, the RBI
clipboard (line 10). Camera: A -> B -> C (left pan close, wide, level) -> C2 -> C wide -> left pan close -> wide ->
whip up-right to D (push to the quote) -> up to E -> level whip left to A (camera(dur) == camera(0)).

## Progress
- [x] facts.py (runs, all old asserts pass + checks of every string shown), script.json (+ fact_notes), photos.json
      (P01 credit_card_tap_terminal_hand, CC0 rawpixel, cropped right of the card's logo), fonts/ + LICENSES.txt
- [x] voice (Chatterbox, 20 Dec): 13 lines; build check 1.00 on 10 lines, lines 2/8/9 0.46-0.78 only because
      the checker splits "S-B-I"/"G-S-T"/"H-D-F-C" into letters (heard as SBI, GST, HDFC). Acronym test before the
      build (scratchpad vtest): plain "EMI" heard as EMI, "E-M-I" misheard. medium.en beam 5 (audio/medium_check.py
      -> audio/voice_check_medium.json): every number and acronym heard right.
- [x] word_times.py -> audio/words.json
- [x] make_board.py (tiles.png), scene.py; probes (3 rounds, every line) + strips of every move checked
- [x] final render #1 (20 Dec, 351 s + 104 s captions): 22 frames + crops checked; fixed the line-2 push (the photo's
      caption was cut at the left edge for ~1 s) and a lint warning (tag row '+ A PROCESSING FEE' -> '+ PROCESSING FEE')
- [x] final render #2 (20 Dec, ~6 min + 88 s captions), 44.03 s: 31 frames + close crops of out/final_captions.mp4
      checked (top line >= 7 %, nothing right of 88 % or left of 5 %, caption band empty, no cut text except
      mid-whip motion blur); first vs last frame: blurred mean diff 1.4/255 (the loop holds)
- [x] meta.json (title 52 chars, description ~2.8 KB, 10 tags, 6 localizations <= 51 chars, thumb_t 1.0,
      thumb_cut 1.0: 0.66 left seams; thumb 1.61 MB)
- [x] film_spec.py -> pipeline/specs/110_no_cost_emi.json, output/110_no_cost_emi.mp4 (111.5 MB), _thumb.png (1.61 MB,
      looked at: hook frame, no seams); upload.build_body dry run: description 3,259 bytes with the credit block
- [x] intermediates deleted (out/chunks, out/burn, probes); out/final.mp4 kept for tools/film_thumb.py

DONE 20 Dec 2026 (not uploaded, not scheduled, not committed).

## Notes
- Scratch: /tmp/claude-0/-home-user/c283dfc0-975e-58fb-a197-58d88a110d6f/scratchpad/110/ (camdbg.py prints the
  camera frame in world px at given times; vtest/ = the acronym test)
- Do NOT upload / schedule / commit (caller does it). pipeline/remake_queue.json status not touched.
- The shared credit file assets/photos/credit_card_tap_terminal_hand.json names the creator "unknown" (rawpixel CC0);
  upload.py's credit block will print that.
