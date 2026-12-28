# 174_deferred_interest_trap: FINISHED (28 Dec 2026)

NEW topic (pillar financing_traps, currency USD). Airs Mon 18 Jan 2027 22:30 IST (Mon 18 Jan, 12:00 pm ET).
Brief: /tmp/claude-0/s/304593061043/scratchpad/brief174.txt. Scratch: /tmp/claude-0/s/304593061043/scratchpad/174/.
Not uploaded, not scheduled, not committed (audio/takes, audio/*.json, narration, fonts/ not in git yet: commit them
so the frozen voice survives a machine change).
Title: "No Interest If Paid in Full? The Deferred Interest Trap" (55 characters; the working title).

## Look: THE BEAD RUG
A wide oatmeal wool work rug (2/2 basket weave) in soft morning light, seen from above, laid out like a maths lesson:
golden glass beads on brass wire in squares of 10 x 10 (1 bead = $1), red glass beads for the interest, birch trays
with a raised lip, white cardstock cards in dark ink, a yellow promo card (recreation of the CFPB example's wording),
a plain navy store card (no logo, no number), a round red-ring 25% APR sticker, a month strip with red pencil ticks,
a red rubber DEADLINE stamp, a frosted glass lid with a wooden knob, a red coloured pencil, loose beads. Daylight, not
night (every recent film is a night look). Fonts: Lexend 900/800/600, Andika, Gochi Hand (+ Bebas Neue captions).
TRUE SCALE: the $400 TV = 400 gold beads; 25 leave per month for 12 months ($300); one square of 100 stays; under the
frosted lid 65 red beads gather month by month and are uncovered at the deadline: 100 + 65 = $165 (the hook shows
the same 100 + 65 at frame 0). The lesson: 400 small beads gone in 11 handfuls; true 0%: 100 gold, the 65 struck out.

## Research (28 Dec 2026) -- details and quotes in facts.py
- CFPB blog (Gail Hillebrand, 8 Jun 2017; archived, page modified 25 Jun 2026): $400 TV, "No interest if paid in full in
  12 months", $25 a month -> $300 paid, $100 left, 25% during the promo, $65 accrued, owe $165 (0% promo: owe $100);
  "Look for the 'if.'" CONFIRMED word for word (page text saved in scratch 174/src/cfpb.txt). $65 re-checked: 25%/12
  on the balance before each payment = 65.625 (asserted floor 65).
- Bankrate press release 15 Sep 2025: retail cards average 30.14% APR (110 cards surveyed 21 Jul 2025), store-only
  31.64%, co-branded 28.65%. CONFIRMED (scratch 174/src/bankrate.txt); the study page (modified 26 Oct 2026) is still
  the 2025 study, no 2026 retail study found.
- 'divide the price by one month less than the promo': the film's own rule of thumb ($400 / 11 = $36.37 rounded up,
  asserted); labelled A RULE OF THUMB, NOT FINANCIAL ADVICE on screen.

## Progress
- [x] research, facts.py (asserts), make_script.py -> script.json (123 words, 12 lines, 4 takes); beats lint 0
- [x] voice test (scratch 174/voicetest): CFPB's, Bankrate, 30.14 percent, 165, "if" all heard right (medium.en)
- [x] voice v1 (Chatterbox): small.en all >= 0.95; line 2 'catch in' heard 'catch and' (small + medium) -> re-worded
      'catch behind', T01_hook re-voiced (--only), voice_check.json merged (v1 takes in scratch 174/takes_v1)
- [x] gaps widened in make_script.py, KEEP_TAKES=1 voice: timeline 38.73 s; words.json written
- [x] medium.en beam 5 (audio/voice_check_medium.json): 1.00 on 1-8, 10-12; 9 0.73 = 'Bank rate' (tokenisation
      only). small.en (audio/voice_check.json): 1.00 on all 12. VOICE FROZEN.
- [x] fonts (fonts/LICENSES.txt), make_board.py (rug, card, birch, frost, bead sprites, shadows), scene.py
- [x] probes p1-p7 (scratch 174/): fixed a segfault (backdrop blur needs a Paint), away windows (text cut at the top
      edge), the right label column crossing the 88% line (tray pitch 100 -> 88), lid label as red pencil, bigger
      deadline stamp, G1 'if' scrap bigger, G3 bead comparison, props (red pencil, loose beads)
- [x] make_score.py (felt piano, pad, glass bell, low pulse, bead clatters on the effects bus; reads/writes sfx.wav as
      24-bit with a round-trip assert), final_steps.sh, make_meta.py -> meta.json, photos.json (recreation: the promo
      card), credits.md
- [x] final #1 (render ~6 min): 29 frames (scratch 174/fin1_a.jpg, fin1_b.jpg, fin1x.jpg), crops1.jpg; noise_scan
      2/154; edge audit 0. Found: rug weave read as plaid at phone scale -> calmer; empty lower half at the start of
      line 3 -> tray in earlier + top-anchored framing; pencil cue gain 0.32 -> 0.22
- [x] final #2 (1161 frames, 38.70 s; mix -15.0 LUFS, music stem -32.8 LUFS): 25 frames (fin2_a.jpg, fin2_b.jpg),
      crops2.jpg, strips of 7 camera moves (strips2a.jpg, strips2b.jpg): clean; edge audit (scratch 174/tools/edges.py)
      0 issues at rest; noise_scan 1/154 (pencil at 30.75 s); loop seam 1.77/255 mean (grain only)
- [x] thumbnails compared (scratch 174/thumbs.jpg): cut 0.67 shows seams on the rug -> thumb_t 1.6, thumb_cut 1.0
- [x] film_spec.py -> pipeline/specs/174_deferred_interest_trap.json, output/174_deferred_interest_trap.mp4
      (= out/final_captions.mp4, 66.8 MB), output/174_deferred_interest_trap_thumb.png (1.82 MB, 810x1440)
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav); out/final.mp4 + final_captions.mp4 kept

To rebuild sound + film: films/174_deferred_interest_trap/final_steps.sh (delete audio/sfx_base.wav first if
build_sfx changed), then python3 make_meta.py 1.6 1.0 and tools/film_spec.py. make_score.py merges the bead sounds
into audio/sfx.wav (build_sfx's own output is kept as audio/sfx_base.wav). audio/medium_check.py is a copy of 173's.
